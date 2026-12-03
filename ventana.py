"""Controlador: carga los .ui hechos en Qt Designer y los conecta con la lógica (logica.py)."""
from datetime import date

from PySide6.QtCore import QDate, QFile, QObject, QSettings, QSize, Qt, QTimer
from PySide6.QtGui import QColor, QIcon, QPixmap
from PySide6.QtUiTools import QUiLoader
from PySide6.QtWidgets import (
    QAbstractItemView, QApplication, QButtonGroup, QCalendarWidget, QHeaderView, QInputDialog, QLineEdit,
    QListView, QListWidgetItem, QMessageBox, QPushButton, QTableWidgetItem,
)

import logica
from logica import ErrorNegocio

ROL = Qt.ItemDataRole.UserRole

# clave del servicio -> botón de la pantalla 2
BOTONES_SERVICIO = {
    "corte_hombre": "btn_srv_corte_hombre",
    "corte_mujer": "btn_srv_corte_mujer",
    "base_cabello": "btn_srv_base",
    "tintes": "btn_srv_tintes",
    "peinado_express": "btn_srv_peinado",
}
# clave del servicio -> pantalla de confirmación (Pantallas 4A-4D)
DESTINO = {
    "corte_hombre": "page_confirm_corte",
    "corte_mujer": "page_confirm_corte",
    "tintes": "page_tintes",
    "peinado_express": "page_peinado_express",
    "base_cabello": "page_base_cabello",
}
ETIQUETA_ESTADO = {"ok": "Disponible", "bajo": "Por reponer", "agotado": "Agotado"}
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]


def fecha_larga(d: date) -> str:
    return f"{DIAS[d.weekday()]} {d.day} de {MESES[d.month - 1]} de {d.year}"


def cargar_ui(ruta, padre=None):
    archivo = QFile(str(ruta))
    if not archivo.open(QFile.OpenModeFlag.ReadOnly):
        raise RuntimeError(f"No se pudo abrir {ruta}")
    try:
        widget = QUiLoader().load(archivo, padre)
    finally:
        archivo.close()
    if widget is None:
        raise RuntimeError(f"El archivo {ruta} no es un .ui válido")
    return widget


def fila(titulo, valor):
    return f"<p style='margin:3px 0'><span style='color:#6F665C'>{titulo}</span><br><b>{valor}</b></p>"


class Controlador:
    def __init__(self, carpeta_ui):
        self.carpeta_ui = carpeta_ui
        self.ui = cargar_ui(carpeta_ui / "main.ui")
        self.ajustes = QSettings("SalonBelleza", "AgendaSalon")

        self.hist = ["page_registro"]
        self.servicios = {}
        self.nombre = self.celular = ""
        self.servicio = None
        self.fecha = None
        self.hora = None

        self.stack = self.w("stack")
        self._conectar_cliente()
        self._conectar_duena()

        self.temporizador = QTimer(self.ui)  # refresca el panel de la dueña cada minuto
        self.temporizador.timeout.connect(self._refrescar_si_visible)
        self.temporizador.start(60_000)

        self.w("lbl_salon").setText(logica.SALON_NOMBRE)
        self.ui.setWindowTitle(f"{logica.SALON_NOMBRE} · Agenda")
        self.nombre_guardado()
        self.ejecutar(self.cargar_catalogo)

    # ------------------------------------------------------------ utilidades
    def w(self, nombre):
        obj = self.ui.findChild(QObject, nombre)
        if obj is None:
            raise RuntimeError(f"No encuentro el widget '{nombre}' en main.ui. ¿Le cambiaste el objectName en Designer?")
        return obj

    def ejecutar(self, funcion, *args):
        """Corre una acción de base de datos mostrando mensajes amables si algo falla."""
        QApplication.setOverrideCursor(Qt.CursorShape.WaitCursor)
        try:
            return funcion(*args)
        except ErrorNegocio as e:
            QApplication.restoreOverrideCursor()
            QMessageBox.warning(self.ui, "Aviso", str(e))
            return None
        except Exception as e:
            QApplication.restoreOverrideCursor()
            QMessageBox.critical(self.ui, "Error de conexión",
                                 f"No se pudo completar la acción. Revisa tu internet.\n\n{e}")
            return None
        finally:
            while QApplication.overrideCursor() is not None:
                QApplication.restoreOverrideCursor()

    def mostrar(self, pagina):
        self.stack.setCurrentWidget(self.w(pagina))

    def ir(self, pagina):
        self.hist.append(pagina)
        self.mostrar(pagina)

    def atras(self):
        if len(self.hist) > 1:
            self.hist.pop()
            self.mostrar(self.hist[-1])
            if self.hist[-1] == "page_duena":
                self.ejecutar(self.refrescar_duena)

    # ------------------------------------------------------------ conexiones
    def _conectar_cliente(self):
        for boton in self.ui.findChildren(QPushButton):
            if boton.objectName().startswith("btn_back"):
                boton.clicked.connect(self.atras)

        self.w("btn_continuar").clicked.connect(self.continuar)
        self.w("txt_celular").returnPressed.connect(self.continuar)
        self.w("txt_nombre").returnPressed.connect(self.w("txt_celular").setFocus)
        self.w("btn_duena").clicked.connect(self.entrar_duena)

        for clave, nombre_boton in BOTONES_SERVICIO.items():
            self.w(nombre_boton).clicked.connect(lambda _=False, c=clave: self.elegir_servicio(c))

        cal = self.w("cal_fecha")
        cal.setVerticalHeaderFormat(QCalendarWidget.VerticalHeaderFormat.NoVerticalHeader)
        cal.setHorizontalHeaderFormat(QCalendarWidget.HorizontalHeaderFormat.ShortDayNames)
        cal.setFirstDayOfWeek(Qt.DayOfWeek.Monday)
        cal.setMinimumDate(QDate.currentDate())
        cal.setMaximumDate(QDate.currentDate().addDays(logica.MAX_DIAS))
        cal.selectionChanged.connect(lambda: self.ejecutar(self.cargar_horarios))

        lista = self.w("lst_horarios")
        lista.setViewMode(QListView.ViewMode.IconMode)
        lista.setResizeMode(QListView.ResizeMode.Adjust)
        lista.setMovement(QListView.Movement.Static)
        lista.setGridSize(QSize(104, 48))
        lista.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        lista.itemSelectionChanged.connect(self.horario_elegido)
        self.w("btn_siguiente").clicked.connect(self.siguiente)

        tintes = self.w("lst_tintes")
        tintes.setViewMode(QListView.ViewMode.IconMode)
        tintes.setResizeMode(QListView.ResizeMode.Adjust)
        tintes.setMovement(QListView.Movement.Static)
        tintes.setIconSize(QSize(64, 40))
        tintes.setGridSize(QSize(120, 92))
        tintes.setWordWrap(True)
        tintes.itemSelectionChanged.connect(self.tinte_elegido)

        self.grupo_peinado = QButtonGroup(self.ui)
        self.grupo_peinado.addButton(self.w("rb_alaciado"))
        self.grupo_peinado.addButton(self.w("rb_rizos"))
        self.w("lbl_alaciado_det").setText(logica.PEINADOS["alaciado"][1])
        self.w("lbl_rizos_det").setText(logica.PEINADOS["rizos"][1])
        self.grupo_peinado.buttonToggled.connect(self.peinado_elegido)

        for boton in ("corte", "tinte", "peinado", "base"):
            self.w(f"btn_confirmar_{boton}").clicked.connect(self.confirmar)
        self.w("btn_otra_cita").clicked.connect(self.otra_cita)

    def _conectar_duena(self):
        self.w("btn_salir_duena").clicked.connect(self.salir_duena)
        self.w("btn_gestionar_productos").clicked.connect(self.abrir_productos)
        self.w("btn_cancelar_cita").clicked.connect(self.cancelar_cita)
        self.w("btn_agregar").clicked.connect(lambda: self.dialogo_producto(None))
        self.w("btn_editar").clicked.connect(self.editar_producto)
        self.w("btn_eliminar").clicked.connect(self.eliminar_producto)
        self.w("txt_buscar").textChanged.connect(self.filtrar_productos)

        self._preparar_tabla("tbl_citas", ["Hora", "Cliente", "Celular", "Servicio / variante", "Costo"])
        self._preparar_tabla("tbl_prod_resumen", ["Producto", "Categoría", "Existencia", "Estado"])
        self._preparar_tabla("tbl_productos", ["Producto", "Categoría", "Existencia", "Mínimo", "Estado"])
        self.w("lbl_aviso_frame").hide()

    def _preparar_tabla(self, nombre, columnas):
        t = self.w(nombre)
        t.setColumnCount(len(columnas))
        t.setHorizontalHeaderLabels(columnas)
        t.verticalHeader().hide()
        t.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        t.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        t.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        t.setAlternatingRowColors(True)
        t.setShowGrid(False)
        t.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

    # ------------------------------------------------------------ Pantalla 1: registro
    def nombre_guardado(self):
        self.w("txt_nombre").setText(self.ajustes.value("nombre", "", str))
        self.w("txt_celular").setText(self.ajustes.value("celular", "", str))

    def continuar(self):
        import re
        nombre = " ".join(self.w("txt_nombre").text().split())
        celular = re.sub(r"[\s\-()+]", "", self.w("txt_celular").text())
        error = self.w("lbl_error_registro")
        if len(nombre) < 2:
            error.setText("Escribe tu nombre (mínimo 2 letras).")
            self.w("txt_nombre").setFocus()
            return
        if not re.fullmatch(r"\d{10,13}", celular):
            error.setText("El celular debe tener 10 dígitos.")
            self.w("txt_celular").setFocus()
            return
        error.setText("")
        self.nombre, self.celular = nombre, celular
        self.ajustes.setValue("nombre", nombre)  # se guarda localmente en este equipo
        self.ajustes.setValue("celular", celular)
        self.w("lbl_saludo").setText(f"Hola, {nombre.split()[0]}. ¿Qué servicio quieres?")
        self.ir("page_servicios")

    # ------------------------------------------------------------ Pantalla 2: servicios
    def cargar_catalogo(self):
        self.servicios = {s["clave"]: s for s in logica.servicios()}
        for clave, nombre_boton in BOTONES_SERVICIO.items():
            s = self.servicios.get(clave)
            if s:
                prefijo = "" if s["precio_min"] == s["precio_max"] else "desde "
                self.w(nombre_boton).setText(f"{s['nombre']}   ·   {prefijo}${s['precio_min']:,}")

    def elegir_servicio(self, clave):
        if clave not in self.servicios:
            QMessageBox.warning(self.ui, "Aviso", "El catálogo no se ha cargado. Revisa tu conexión.")
            return
        self.servicio, self.hora = clave, None
        self.w("btn_siguiente").setEnabled(False)
        cal = self.w("cal_fecha")
        cal.setMinimumDate(QDate.currentDate())
        cal.setMaximumDate(QDate.currentDate().addDays(logica.MAX_DIAS))
        cal.blockSignals(True)
        cal.setSelectedDate(QDate.currentDate())
        cal.blockSignals(False)
        self.ejecutar(self.cargar_horarios)
        self.ir("page_agenda")

    # ------------------------------------------------------------ Pantalla 3: día y hora
    def cargar_horarios(self):
        lista = self.w("lst_horarios")
        lista.clear()
        self.hora = None
        self.w("btn_siguiente").setEnabled(False)
        self.fecha = self.w("cal_fecha").selectedDate().toPython()
        try:
            horas = logica.horarios(self.fecha)
        except ErrorNegocio as e:
            item = QListWidgetItem(str(e))
            item.setFlags(Qt.ItemFlag.NoItemFlags)
            lista.addItem(item)
            return
        if not any(ok for _, ok in horas):
            item = QListWidgetItem("No hay horarios libres este día.")
            item.setFlags(Qt.ItemFlag.NoItemFlags)
            lista.addItem(item)
            return
        for hora, libre in horas:
            item = QListWidgetItem(hora if libre else f"{hora}\nocupado")
            item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            item.setData(ROL, hora)
            if not libre:
                item.setFlags(Qt.ItemFlag.NoItemFlags)
            lista.addItem(item)

    def horario_elegido(self):
        seleccion = self.w("lst_horarios").selectedItems()
        self.hora = seleccion[0].data(ROL) if seleccion else None
        self.w("btn_siguiente").setEnabled(self.hora is not None)

    def siguiente(self):
        if not (self.servicio and self.fecha and self.hora):
            return
        destino = DESTINO[self.servicio]
        s = self.servicios[self.servicio]
        base = fila("Servicio", s["nombre"]) + fila("Día", fecha_larga(self.fecha)) + fila("Hora", self.hora)
        precio = logica.formato_precio(s)

        if destino == "page_confirm_corte":
            self.w("lbl_corte_resumen").setText(base)
            self.w("lbl_costo_corte").setText(precio)
        elif destino == "page_tintes":
            self.w("lst_tintes").clear()
            self.w("btn_confirmar_tinte").setEnabled(False)
            self._base_tinte = base + fila("Costo aproximado", precio)
            self.w("lbl_tinte_resumen").setText(self._base_tinte)
            self.ejecutar(self.cargar_tintes)
        elif destino == "page_peinado_express":
            self.grupo_peinado.setExclusive(False)
            self.w("rb_alaciado").setChecked(False)
            self.w("rb_rizos").setChecked(False)
            self.grupo_peinado.setExclusive(True)
            self.w("btn_confirmar_peinado").setEnabled(False)
            self._base_peinado = base + fila("Costo", precio)
            self.w("lbl_peinado_resumen").setText(self._base_peinado)
        elif destino == "page_base_cabello":
            if s["precio_min"] == s["precio_max"]:
                self.w("lbl_rango_precio").setText(f"${s['precio_min']:,}")
            else:
                self.w("lbl_rango_precio").setText(f"Desde ${s['precio_min']:,} hasta ${s['precio_max']:,}")
            self.w("lbl_base_resumen").setText(base)
        self.ir(destino)

    # ------------------------------------------------------------ Pantalla 4B: tintes
    def cargar_tintes(self):
        lista = self.w("lst_tintes")
        for t in logica.tintes():
            pix = QPixmap(64, 40)
            pix.fill(QColor(t["hex"]))
            item = QListWidgetItem(QIcon(pix), f"{t['nombre']}\n{t['codigo']}")
            item.setData(ROL, t["id"])
            item.setTextAlignment(Qt.AlignmentFlag.AlignHCenter)
            lista.addItem(item)

    def tinte_elegido(self):
        seleccion = self.w("lst_tintes").selectedItems()
        self.w("btn_confirmar_tinte").setEnabled(bool(seleccion))
        if seleccion:
            nombre = seleccion[0].text().replace("\n", " · código ")
            self.w("lbl_tinte_resumen").setText(self._base_tinte + fila("Tonalidad", nombre))

    # ------------------------------------------------------------ Pantalla 4C: peinado
    def peinado_elegido(self, _boton=None, _marcado=None):
        clave = self._peinado_clave()
        self.w("btn_confirmar_peinado").setEnabled(clave is not None)
        if clave:
            self.w("lbl_peinado_resumen").setText(self._base_peinado + fila("Estilo", logica.PEINADOS[clave][0]))

    def _peinado_clave(self):
        if self.w("rb_alaciado").isChecked():
            return "alaciado"
        if self.w("rb_rizos").isChecked():
            return "rizos"
        return None

    # ------------------------------------------------------------ Confirmar cualquier cita
    def confirmar(self):
        variante = None
        if self.servicio == "tintes":
            seleccion = self.w("lst_tintes").selectedItems()
            variante = seleccion[0].data(ROL) if seleccion else None
        elif self.servicio == "peinado_express":
            variante = self._peinado_clave()
        try:
            QApplication.setOverrideCursor(Qt.CursorShape.WaitCursor)
            cita = logica.crear_cita(self.nombre, self.celular, self.servicio, variante, self.fecha, self.hora)
        except ErrorNegocio as e:
            QApplication.restoreOverrideCursor()
            QMessageBox.warning(self.ui, "Aviso", str(e))
            if e.conflicto:  # alguien tomó ese horario: volvemos a la agenda
                while len(self.hist) > 1 and self.hist[-1] != "page_agenda":
                    self.hist.pop()
                self.mostrar("page_agenda")
                self.ejecutar(self.cargar_horarios)
            return
        except Exception as e:
            QApplication.restoreOverrideCursor()
            QMessageBox.critical(self.ui, "Error de conexión", f"No se pudo guardar la cita.\n\n{e}")
            return
        finally:
            while QApplication.overrideCursor() is not None:
                QApplication.restoreOverrideCursor()

        detalle = fila("Cliente", self.nombre) + fila("Servicio", cita["servicio"])
        if cita["detalle"]:
            detalle += fila("Detalle", cita["detalle"])
        detalle += fila("Día", fecha_larga(cita["fecha"])) + fila("Hora", cita["hora"]) + fila("Costo", cita["precio"])
        self.w("lbl_exito_detalle").setText(detalle)
        self.hist.append("page_exito")
        self.mostrar("page_exito")

    def otra_cita(self):
        self.servicio = self.fecha = self.hora = None
        self.hist = ["page_registro", "page_servicios"]
        self.mostrar("page_servicios")

    # ------------------------------------------------------------ Pantalla 5: panel de la dueña
    def entrar_duena(self):
        clave, ok = QInputDialog.getText(self.ui, "Panel de la dueña", "Contraseña:", QLineEdit.EchoMode.Password)
        if not ok:
            return
        try:
            acierto = logica.verificar_password(clave)
        except ErrorNegocio as e:
            QMessageBox.warning(self.ui, "Aviso", str(e))
            return
        if not acierto:
            QMessageBox.warning(self.ui, "Acceso denegado", "Contraseña incorrecta.")
            return
        self.hist = ["page_registro", "page_duena"]
        self.ui.resize(1000, 720)
        self.mostrar("page_duena")
        self.ejecutar(self.refrescar_duena)

    def salir_duena(self):
        self.hist = ["page_registro"]
        self.mostrar("page_registro")
        self.ui.resize(460, 780)

    def _refrescar_si_visible(self):
        if self.stack.currentWidget().objectName() == "page_duena":
            self.ejecutar(self.refrescar_duena)

    def refrescar_duena(self):
        hoy = logica.hoy()
        self.w("lbl_fecha_hoy").setText(fecha_larga(hoy))
        self._pintar_citas(logica.citas_del_dia(hoy))
        self.productos = logica.productos()
        self._pintar_productos("tbl_prod_resumen", self.productos, con_minimo=False)
        agotados = [p for p in self.productos if p["estado"] == "agotado"]
        lista = self.w("lst_agotados")
        lista.clear()
        for p in agotados:
            lista.addItem(f"{p['nombre']} · {p['categoria']}")
        self.w("lbl_aviso_frame").setVisible(bool(agotados))

    def _pintar_citas(self, citas):
        t = self.w("tbl_citas")
        t.setRowCount(len(citas))
        for i, c in enumerate(citas):
            precio = f"${c['precio_min']:,}" if c["precio_min"] == c["precio_max"] else f"${c['precio_min']:,}–${c['precio_max']:,}"
            servicio = c["servicio"] + (f" · {c['variante']}" if c["variante"] else "")
            for j, texto in enumerate([c["hora"], c["cliente"], c["celular"], servicio, precio]):
                item = QTableWidgetItem(texto)
                if j == 0:
                    item.setData(ROL, c["id"])
                t.setItem(i, j, item)

    def cancelar_cita(self):
        t = self.w("tbl_citas")
        fila_sel = t.currentRow()
        if fila_sel < 0:
            QMessageBox.information(self.ui, "Citas", "Selecciona primero una cita de la tabla.")
            return
        cid = t.item(fila_sel, 0).data(ROL)
        cliente = t.item(fila_sel, 1).text()
        if QMessageBox.question(self.ui, "Cancelar cita", f"¿Cancelar la cita de {cliente}? El horario quedará libre.") \
                != QMessageBox.StandardButton.Yes:
            return
        self.ejecutar(logica.cancelar_cita, cid)
        self.ejecutar(self.refrescar_duena)

    # ------------------------------------------------------------ Pantalla 6: gestión de productos
    def _pintar_productos(self, nombre_tabla, productos, con_minimo=True):
        t = self.w(nombre_tabla)
        t.setRowCount(len(productos))
        for i, p in enumerate(productos):
            valores = [p["nombre"], p["categoria"], f"{p['cantidad']} {p['unidad']}"]
            if con_minimo:
                valores.append(str(p["minimo"]))
            valores.append(ETIQUETA_ESTADO[p["estado"]])
            for j, texto in enumerate(valores):
                item = QTableWidgetItem(texto)
                if j == 0:
                    item.setData(ROL, p["id"])
                if p["estado"] == "agotado":
                    item.setBackground(QColor("#FDF2F2"))
                    item.setForeground(QColor("#A93226"))
                elif p["estado"] == "bajo":
                    item.setBackground(QColor("#FFF8E6"))
                    item.setForeground(QColor("#8C6A12"))
                t.setItem(i, j, item)

    def abrir_productos(self):
        self.w("txt_buscar").clear()
        self.ejecutar(self.recargar_productos)
        self.ir("page_productos")

    def recargar_productos(self):
        self.productos = logica.productos()
        self.filtrar_productos()

    def filtrar_productos(self):
        texto = self.w("txt_buscar").text().strip().lower()
        lista = [p for p in getattr(self, "productos", []) if texto in p["nombre"].lower() or texto in p["categoria"].lower()]
        self._pintar_productos("tbl_productos", lista)

    def _producto_seleccionado(self):
        t = self.w("tbl_productos")
        fila_sel = t.currentRow()
        if fila_sel < 0:
            QMessageBox.information(self.ui, "Productos", "Selecciona primero un producto de la tabla.")
            return None
        pid = t.item(fila_sel, 0).data(ROL)
        return next((p for p in self.productos if p["id"] == pid), None)

    def editar_producto(self):
        p = self._producto_seleccionado()
        if p:
            self.dialogo_producto(p)

    def eliminar_producto(self):
        p = self._producto_seleccionado()
        if not p:
            return
        if QMessageBox.question(self.ui, "Eliminar producto", f"¿Eliminar «{p['nombre']}»? No se puede deshacer.") \
                != QMessageBox.StandardButton.Yes:
            return
        self.ejecutar(logica.eliminar_producto, p["id"])
        self.ejecutar(self.recargar_productos)

    def dialogo_producto(self, producto):
        dlg = cargar_ui(self.carpeta_ui / "dialog_producto.ui", self.ui)
        hijo = lambda n: dlg.findChild(QObject, n)  # noqa: E731
        hijo("cmb_p_categoria").addItems(logica.CATEGORIAS)
        hijo("lbl_dlg_titulo").setText("Modificar producto" if producto else "Agregar producto")
        if producto:
            hijo("txt_p_nombre").setText(producto["nombre"])
            hijo("cmb_p_categoria").setCurrentText(producto["categoria"])
            hijo("spn_p_cantidad").setValue(producto["cantidad"])
            hijo("spn_p_minimo").setValue(producto["minimo"])
            hijo("txt_p_unidad").setText(producto["unidad"])

        def guardar():
            datos = (hijo("txt_p_nombre").text(), hijo("cmb_p_categoria").currentText(),
                     hijo("spn_p_cantidad").value(), hijo("spn_p_minimo").value(), hijo("txt_p_unidad").text())
            try:
                QApplication.setOverrideCursor(Qt.CursorShape.WaitCursor)
                if producto:
                    logica.modificar_producto(producto["id"], *datos)
                else:
                    logica.agregar_producto(*datos)
            except ErrorNegocio as e:
                hijo("lbl_p_error").setText(str(e))
                return
            except Exception as e:
                hijo("lbl_p_error").setText(f"Error de conexión: {e}")
                return
            finally:
                while QApplication.overrideCursor() is not None:
                    QApplication.restoreOverrideCursor()
            dlg.accept()

        hijo("btn_p_guardar").clicked.connect(guardar)
        hijo("btn_p_cancelar").clicked.connect(dlg.reject)
        if dlg.exec():
            self.ejecutar(self.recargar_productos)
