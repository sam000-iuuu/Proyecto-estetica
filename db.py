"""Capa de base de datos.

- Con DATABASE_URL (postgresql://...) usa PostgreSQL en la nube (Supabase, Neon, etc.).
- Sin DATABASE_URL usa SQLite local (salon.db) para probar sin internet.

El resto de la app no necesita saber cuál de las dos se está usando.
"""
import os
import sqlite3
from contextlib import contextmanager

DATABASE_URL = os.getenv("DATABASE_URL", "").strip()
USE_PG = DATABASE_URL.startswith(("postgres://", "postgresql://"))
SQLITE_PATH = os.getenv("SQLITE_PATH", os.path.join(os.path.dirname(__file__), "salon.db"))

if USE_PG:
    import psycopg2
    import psycopg2.extras

    INTEGRITY = (psycopg2.IntegrityError,)
else:
    INTEGRITY = (sqlite3.IntegrityError,)


def _connect():
    if USE_PG:
        kwargs = {"connect_timeout": 10, "cursor_factory": psycopg2.extras.RealDictCursor}
        if "sslmode" not in DATABASE_URL:
            kwargs["sslmode"] = "require"
        return psycopg2.connect(DATABASE_URL, **kwargs)
    conn = sqlite3.connect(SQLITE_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def _sql(sql):
    # Escribimos las consultas con "?" y aquí las adaptamos a PostgreSQL.
    return sql.replace("?", "%s") if USE_PG else sql


class Tx:
    """Ejecuta consultas dentro de una misma transacción."""

    def __init__(self, cur):
        self.cur = cur

    def q(self, sql, params=()):
        self.cur.execute(_sql(sql), tuple(params))
        return [dict(r) for r in self.cur.fetchall()]

    def one(self, sql, params=()):
        rows = self.q(sql, params)
        return rows[0] if rows else None

    def exe(self, sql, params=()):
        """INSERT/UPDATE/DELETE. Con RETURNING devuelve la fila; si no, el # de filas afectadas."""
        self.cur.execute(_sql(sql), tuple(params))
        if self.cur.description:
            row = self.cur.fetchone()
            return dict(row) if row else None
        return self.cur.rowcount


@contextmanager
def transaction():
    conn = _connect()
    try:
        yield Tx(conn.cursor())
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def q(sql, params=()):
    with transaction() as tx:
        return tx.q(sql, params)


def one(sql, params=()):
    with transaction() as tx:
        return tx.one(sql, params)


def exe(sql, params=()):
    with transaction() as tx:
        return tx.exe(sql, params)


# ---------------------------------------------------------------- esquema
_PK = "SERIAL PRIMARY KEY" if USE_PG else "INTEGER PRIMARY KEY AUTOINCREMENT"

SCHEMA = [
    """CREATE TABLE IF NOT EXISTS servicios (
        clave TEXT PRIMARY KEY,
        nombre TEXT NOT NULL,
        descripcion TEXT NOT NULL DEFAULT '',
        precio_min INTEGER NOT NULL,
        precio_max INTEGER NOT NULL,
        orden INTEGER NOT NULL DEFAULT 0
    )""",
    f"""CREATE TABLE IF NOT EXISTS tintes (
        id {_PK},
        nombre TEXT NOT NULL,
        codigo TEXT NOT NULL,
        hex TEXT NOT NULL,
        activo INTEGER NOT NULL DEFAULT 1
    )""",
    f"""CREATE TABLE IF NOT EXISTS clientes (
        id {_PK},
        nombre TEXT NOT NULL,
        celular TEXT NOT NULL UNIQUE,
        creado TEXT NOT NULL
    )""",
    f"""CREATE TABLE IF NOT EXISTS citas (
        id {_PK},
        cliente_id INTEGER NOT NULL REFERENCES clientes(id),
        servicio TEXT NOT NULL REFERENCES servicios(clave),
        variante TEXT NOT NULL DEFAULT '',
        fecha TEXT NOT NULL,
        hora TEXT NOT NULL,
        precio_min INTEGER NOT NULL,
        precio_max INTEGER NOT NULL,
        estado TEXT NOT NULL DEFAULT 'confirmada',
        creado TEXT NOT NULL
    )""",
    # Evita que dos personas reserven el mismo día y hora (aunque pulsen a la vez).
    "CREATE UNIQUE INDEX IF NOT EXISTS ux_cita_horario ON citas(fecha, hora) WHERE estado = 'confirmada'",
    "CREATE INDEX IF NOT EXISTS ix_citas_fecha ON citas(fecha)",
    f"""CREATE TABLE IF NOT EXISTS productos (
        id {_PK},
        nombre TEXT NOT NULL,
        categoria TEXT NOT NULL DEFAULT 'Otros',
        cantidad INTEGER NOT NULL DEFAULT 0,
        minimo INTEGER NOT NULL DEFAULT 2,
        unidad TEXT NOT NULL DEFAULT 'pzas',
        actualizado TEXT NOT NULL
    )""",
]

# Precios de EJEMPLO (MXN). La dueña los cambia desde /duena/precios.
SERVICIOS_INICIALES = [
    ("corte_hombre", "Corte de cabello hombre", "Corte y arreglo a tu estilo.", 150, 150, 1),
    ("corte_mujer", "Corte de cabello mujer", "Corte, forma y acabado.", 250, 250, 2),
    ("base_cabello", "Base de cabello (rizos permanentes)", "Rizos que duran meses.", 900, 1800, 3),
    ("tintes", "Tintes", "Color completo con tonalidad a elegir.", 450, 900, 4),
    ("peinado_express", "Peinado express", "Alaciado o rizos, listo en poco tiempo.", 300, 300, 5),
]

TINTES_INICIALES = [
    ("Negro natural", "1.0", "#1B1816"),
    ("Castaño oscuro", "3.0", "#3B2A20"),
    ("Chocolate", "4.77", "#4E2E22"),
    ("Castaño medio", "4.0", "#5A3A27"),
    ("Castaño claro", "5.0", "#7A5238"),
    ("Caoba", "5.5", "#6E2F25"),
    ("Rojo cereza", "66.46", "#7B1E2B"),
    ("Cobrizo", "7.4", "#B5683A"),
    ("Rubio oscuro", "6.0", "#9A7448"),
    ("Rubio medio", "7.0", "#B58E5B"),
    ("Rubio dorado", "7.3", "#C29A45"),
    ("Rubio claro", "8.0", "#CDA878"),
    ("Rubio ceniza", "8.1", "#C2B49A"),
    ("Rubio platino", "10.0", "#E6D9B8"),
]

PRODUCTOS_DEMO = [
    ("Tinte Castaño medio 4.0", "Tintes", 6, 3, "tubos"),
    ("Tinte Rubio ceniza 8.1", "Tintes", 0, 3, "tubos"),
    ("Oxidante 20 vol", "Tintes", 2, 3, "litros"),
    ("Solución para rizos permanentes", "Base / Rizos permanentes", 4, 2, "frascos"),
    ("Neutralizante para permanente", "Base / Rizos permanentes", 0, 2, "frascos"),
    ("Spray fijador", "Peinado", 5, 2, "pzas"),
    ("Crema alaciadora", "Peinado", 3, 2, "pzas"),
]


def init_db(now_iso, seed_demo=True):
    with transaction() as tx:
        for stmt in SCHEMA:
            tx.exe(stmt)
        if not tx.one("SELECT clave FROM servicios LIMIT 1"):
            for row in SERVICIOS_INICIALES:
                tx.exe(
                    "INSERT INTO servicios (clave, nombre, descripcion, precio_min, precio_max, orden) "
                    "VALUES (?, ?, ?, ?, ?, ?)",
                    row,
                )
        if not tx.one("SELECT id FROM tintes LIMIT 1"):
            for row in TINTES_INICIALES:
                tx.exe("INSERT INTO tintes (nombre, codigo, hex) VALUES (?, ?, ?)", row)
        if seed_demo and not tx.one("SELECT id FROM productos LIMIT 1"):
            for nombre, cat, cant, minimo, unidad in PRODUCTOS_DEMO:
                tx.exe(
                    "INSERT INTO productos (nombre, categoria, cantidad, minimo, unidad, actualizado) "
                    "VALUES (?, ?, ?, ?, ?, ?)",
                    (nombre, cat, cant, minimo, unidad, now_iso),
                )
