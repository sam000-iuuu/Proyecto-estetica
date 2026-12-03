"""Lógica del salón (sin nada de Qt): horarios, citas, productos y acceso de la dueña.

La ventana (ventana.py) solo llama a estas funciones; así se pueden probar sin interfaz.
"""
import hmac
import os
import re
import time
from datetime import date, datetime, timedelta

import db

try:
    from zoneinfo import ZoneInfo

    TZ = ZoneInfo(os.getenv("TZ_SALON", "America/Mexico_City"))
except Exception:  # Windows sin paquete tzdata
    TZ = None


def _entero(nombre, defecto):
    try:
        return int(os.getenv(nombre, defecto))
    except ValueError:
        return defecto


SALON_NOMBRE = os.getenv("SALON_NOMBRE", "Mi Salón de Belleza")
HORA_INICIO = _entero("HORA_INICIO", 9)
HORA_FIN = _entero("HORA_FIN", 19)
INTERVALO_MIN = max(15, _entero("INTERVALO_MIN", 60))
MAX_DIAS = _entero("MAX_DIAS", 60)
DIAS_CERRADOS = {int(x) for x in os.getenv("DIAS_CERRADOS", "6").split(",") if x.strip().isdigit()}

CATEGORIAS = ["Tintes", "Base / Rizos permanentes", "Peinado", "Cuidado capilar", "Herramientas", "Otros"]

PEINADOS = {
    "alaciado": ("Alaciado", "Cabello liso, suave y con brillo, con secado y plancha."),
    "rizos": ("Rizos", "Rizos definidos y con volumen, listos para lucir."),
}


class ErrorNegocio(Exception):
    """Error que se le puede mostrar tal cual a la usuaria."""

    def __init__(self, mensaje, conflicto=False):
        super().__init__(mensaje)
        self.conflicto = conflicto


def ahora():
    return datetime.now(TZ) if TZ else datetime.now()


def hoy():
    return ahora().date()


def iniciar():
    db.init_db(ahora().isoformat(timespec="seconds"), seed_demo=os.getenv("SEED_DEMO", "1") == "1")


# ------------------------------------------------------------------ catálogo
def servicios():
    return db.q("SELECT * FROM servicios ORDER BY orden")


def tintes():
    return db.q("SELECT id, nombre, codigo, hex FROM tintes WHERE activo = 1 ORDER BY id")


def formato_precio(s):
    if s["precio_min"] == s["precio_max"]:
        return f"${s['precio_min']:,}"
    return f"${s['precio_min']:,} – ${s['precio_max']:,}"


# ------------------------------------------------------------------ horarios
def _validar_fecha(fecha):
    if fecha < hoy():
        raise ErrorNegocio("Esa fecha ya pasó.")
    if fecha > hoy() + timedelta(days=MAX_DIAS):
        raise ErrorNegocio(f"Solo se puede agendar con {MAX_DIAS} días de anticipación.")
    if fecha.weekday() in DIAS_CERRADOS:
        raise ErrorNegocio("El salón no abre ese día.")


def _horas_del_dia():
    horas, minuto = [], HORA_INICIO * 60
    while minuto + INTERVALO_MIN <= HORA_FIN * 60:
        horas.append(f"{minuto // 60:02d}:{minuto % 60:02d}")
        minuto += INTERVALO_MIN
    return horas


def _horarios(fecha, tx=None):
    sql = "SELECT hora FROM citas WHERE fecha = ? AND estado = 'confirmada'"
    filas = tx.q(sql, (fecha.isoformat(),)) if tx else db.q(sql, (fecha.isoformat(),))
    ocupadas = {r["hora"] for r in filas}
    ahora_hhmm = ahora().strftime("%H:%M")
    return [
        (h, h not in ocupadas and not (fecha == hoy() and h <= ahora_hhmm))
        for h in _horas_del_dia()
    ]


def horarios(fecha):
    """[(hora 'HH:MM', disponible)] — lanza ErrorNegocio si el día no se puede agendar."""
    _validar_fecha(fecha)
    return _horarios(fecha)


# ------------------------------------------------------------------ citas
def crear_cita(nombre, celular, servicio, variante, fecha, hora):
    nombre = " ".join(str(nombre).split())
    celular = re.sub(r"[\s\-()+]", "", str(celular))
    if not 2 <= len(nombre) <= 60:
        raise ErrorNegocio("Escribe tu nombre (mínimo 2 letras).")
    if not re.fullmatch(r"\d{10,13}", celular):
        raise ErrorNegocio("El celular debe tener 10 dígitos.")

    srv = db.one("SELECT * FROM servicios WHERE clave = ?", (servicio,))
    if not srv:
        raise ErrorNegocio("Servicio no válido.")

    detalle = ""
    if servicio == "tintes":
        t = db.one("SELECT * FROM tintes WHERE id = ? AND activo = 1", (variante,))
        if not t:
            raise ErrorNegocio("Elige una tonalidad de la gama.")
        detalle = f"{t['nombre']} ({t['codigo']})"
    elif servicio == "peinado_express":
        if variante not in PEINADOS:
            raise ErrorNegocio("Elige Alaciado o Rizos.")
        detalle = PEINADOS[variante][0]

    _validar_fecha(fecha)
    marca = ahora().isoformat(timespec="seconds")
    try:
        with db.transaction() as tx:
            libres = {h for h, ok in _horarios(fecha, tx) if ok}
            if hora not in libres:
                raise ErrorNegocio("Ese horario ya no está disponible. Elige otro.", conflicto=True)
            cliente = tx.exe(
                "INSERT INTO clientes (nombre, celular, creado) VALUES (?, ?, ?) "
                "ON CONFLICT (celular) DO UPDATE SET nombre = excluded.nombre RETURNING id",
                (nombre, celular, marca),
            )
            cita = tx.exe(
                "INSERT INTO citas (cliente_id, servicio, variante, fecha, hora, precio_min, precio_max, creado) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?) RETURNING id",
                (cliente["id"], servicio, detalle, fecha.isoformat(), hora,
                 srv["precio_min"], srv["precio_max"], marca),
            )
    except db.INTEGRITY:
        raise ErrorNegocio("Ese horario acaba de ser reservado. Elige otro.", conflicto=True)

    return {"id": cita["id"], "servicio": srv["nombre"], "detalle": detalle,
            "fecha": fecha, "hora": hora, "precio": formato_precio(srv)}


# ------------------------------------------------------------------ panel de la dueña
_intentos = []


def verificar_password(texto):
    """True/False. Bloquea 5 minutos tras 5 intentos fallidos."""
    esperada = os.getenv("DUENA_PASSWORD", "")
    ahora_ts = time.time()
    _intentos[:] = [t for t in _intentos if ahora_ts - t < 300]
    if len(_intentos) >= 5:
        raise ErrorNegocio("Demasiados intentos. Espera unos minutos.")
    if esperada and hmac.compare_digest(texto.encode(), esperada.encode()):
        return True
    _intentos.append(ahora_ts)
    return False


def citas_del_dia(fecha):
    return db.q(
        "SELECT c.id, c.hora, c.variante, c.precio_min, c.precio_max, s.nombre AS servicio, "
        "cl.nombre AS cliente, cl.celular "
        "FROM citas c JOIN clientes cl ON cl.id = c.cliente_id JOIN servicios s ON s.clave = c.servicio "
        "WHERE c.fecha = ? AND c.estado = 'confirmada' ORDER BY c.hora",
        (fecha.isoformat(),),
    )


def cancelar_cita(cita_id):
    if not db.exe("UPDATE citas SET estado = 'cancelada' WHERE id = ? AND estado = 'confirmada'", (cita_id,)):
        raise ErrorNegocio("La cita ya no existe.")


def estado_producto(p):
    if p["cantidad"] <= 0:
        return "agotado"
    return "bajo" if p["cantidad"] <= p["minimo"] else "ok"


def productos():
    lista = db.q(
        "SELECT * FROM productos ORDER BY "
        "CASE WHEN cantidad <= 0 THEN 0 WHEN cantidad <= minimo THEN 1 ELSE 2 END, nombre"
    )
    for p in lista:
        p["estado"] = estado_producto(p)
    return lista


def _validar_producto(nombre, categoria, cantidad, minimo, unidad):
    nombre = " ".join(str(nombre).split())
    unidad = " ".join(str(unidad).split()) or "pzas"
    if not 2 <= len(nombre) <= 80:
        raise ErrorNegocio("El nombre debe tener entre 2 y 80 caracteres.")
    if categoria not in CATEGORIAS:
        raise ErrorNegocio("Categoría no válida.")
    if not (0 <= int(cantidad) <= 100000 and 0 <= int(minimo) <= 100000):
        raise ErrorNegocio("Existencia y mínimo deben ser números de 0 en adelante.")
    if len(unidad) > 15:
        raise ErrorNegocio("La unidad es muy larga (máx. 15 caracteres).")
    return nombre, categoria, int(cantidad), int(minimo), unidad


def agregar_producto(nombre, categoria, cantidad, minimo, unidad):
    datos = _validar_producto(nombre, categoria, cantidad, minimo, unidad)
    db.exe(
        "INSERT INTO productos (nombre, categoria, cantidad, minimo, unidad, actualizado) VALUES (?, ?, ?, ?, ?, ?)",
        (*datos, ahora().isoformat(timespec="seconds")),
    )


def modificar_producto(pid, nombre, categoria, cantidad, minimo, unidad):
    datos = _validar_producto(nombre, categoria, cantidad, minimo, unidad)
    n = db.exe(
        "UPDATE productos SET nombre = ?, categoria = ?, cantidad = ?, minimo = ?, unidad = ?, actualizado = ? WHERE id = ?",
        (*datos, ahora().isoformat(timespec="seconds"), pid),
    )
    if not n:
        raise ErrorNegocio("El producto ya no existe.")


def eliminar_producto(pid):
    if not db.exe("DELETE FROM productos WHERE id = ?", (pid,)):
        raise ErrorNegocio("El producto ya no existe.")
