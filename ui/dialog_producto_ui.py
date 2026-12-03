# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'dialog_producto.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QDialog, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QSpinBox, QVBoxLayout, QWidget)

class Ui_DialogProducto(object):
    def setupUi(self, DialogProducto):
        if not DialogProducto.objectName():
            DialogProducto.setObjectName(u"DialogProducto")
        DialogProducto.resize(420, 420)
        DialogProducto.setModal(True)
        self.dlg_lay = QVBoxLayout(DialogProducto)
        self.dlg_lay.setSpacing(10)
        self.dlg_lay.setObjectName(u"dlg_lay")
        self.dlg_lay.setContentsMargins(20, 18, 20, 18)
        self.lbl_dlg_titulo = QLabel(DialogProducto)
        self.lbl_dlg_titulo.setObjectName(u"lbl_dlg_titulo")
        self.lbl_dlg_titulo.setWordWrap(True)

        self.dlg_lay.addWidget(self.lbl_dlg_titulo)

        self.campo_lay_1 = QVBoxLayout()
        self.campo_lay_1.setSpacing(4)
        self.campo_lay_1.setObjectName(u"campo_lay_1")
        self.campo_lay_1.setContentsMargins(0, 0, 0, 0)
        self.cap_campo_1 = QLabel(DialogProducto)
        self.cap_campo_1.setObjectName(u"cap_campo_1")
        self.cap_campo_1.setWordWrap(True)

        self.campo_lay_1.addWidget(self.cap_campo_1)

        self.txt_p_nombre = QLineEdit(DialogProducto)
        self.txt_p_nombre.setObjectName(u"txt_p_nombre")
        self.txt_p_nombre.setMaxLength(80)
        self.txt_p_nombre.setMinimumSize(QSize(0, 42))

        self.campo_lay_1.addWidget(self.txt_p_nombre)


        self.dlg_lay.addLayout(self.campo_lay_1)

        self.campo_lay_2 = QVBoxLayout()
        self.campo_lay_2.setSpacing(4)
        self.campo_lay_2.setObjectName(u"campo_lay_2")
        self.campo_lay_2.setContentsMargins(0, 0, 0, 0)
        self.cap_campo_2 = QLabel(DialogProducto)
        self.cap_campo_2.setObjectName(u"cap_campo_2")
        self.cap_campo_2.setWordWrap(True)

        self.campo_lay_2.addWidget(self.cap_campo_2)

        self.cmb_p_categoria = QComboBox(DialogProducto)
        self.cmb_p_categoria.setObjectName(u"cmb_p_categoria")
        self.cmb_p_categoria.setMinimumSize(QSize(0, 42))

        self.campo_lay_2.addWidget(self.cmb_p_categoria)


        self.dlg_lay.addLayout(self.campo_lay_2)

        self.dlg_fila = QHBoxLayout()
        self.dlg_fila.setSpacing(10)
        self.dlg_fila.setObjectName(u"dlg_fila")
        self.dlg_fila.setContentsMargins(0, 0, 0, 0)
        self.campo_lay_3 = QVBoxLayout()
        self.campo_lay_3.setSpacing(4)
        self.campo_lay_3.setObjectName(u"campo_lay_3")
        self.campo_lay_3.setContentsMargins(0, 0, 0, 0)
        self.cap_campo_3 = QLabel(DialogProducto)
        self.cap_campo_3.setObjectName(u"cap_campo_3")
        self.cap_campo_3.setWordWrap(True)

        self.campo_lay_3.addWidget(self.cap_campo_3)

        self.spn_p_cantidad = QSpinBox(DialogProducto)
        self.spn_p_cantidad.setObjectName(u"spn_p_cantidad")
        self.spn_p_cantidad.setMaximum(100000)
        self.spn_p_cantidad.setMinimumSize(QSize(0, 42))

        self.campo_lay_3.addWidget(self.spn_p_cantidad)


        self.dlg_fila.addLayout(self.campo_lay_3)

        self.campo_lay_4 = QVBoxLayout()
        self.campo_lay_4.setSpacing(4)
        self.campo_lay_4.setObjectName(u"campo_lay_4")
        self.campo_lay_4.setContentsMargins(0, 0, 0, 0)
        self.cap_campo_4 = QLabel(DialogProducto)
        self.cap_campo_4.setObjectName(u"cap_campo_4")
        self.cap_campo_4.setWordWrap(True)

        self.campo_lay_4.addWidget(self.cap_campo_4)

        self.spn_p_minimo = QSpinBox(DialogProducto)
        self.spn_p_minimo.setObjectName(u"spn_p_minimo")
        self.spn_p_minimo.setMaximum(100000)
        self.spn_p_minimo.setValue(2)
        self.spn_p_minimo.setMinimumSize(QSize(0, 42))

        self.campo_lay_4.addWidget(self.spn_p_minimo)


        self.dlg_fila.addLayout(self.campo_lay_4)


        self.dlg_lay.addLayout(self.dlg_fila)

        self.campo_lay_5 = QVBoxLayout()
        self.campo_lay_5.setSpacing(4)
        self.campo_lay_5.setObjectName(u"campo_lay_5")
        self.campo_lay_5.setContentsMargins(0, 0, 0, 0)
        self.cap_campo_5 = QLabel(DialogProducto)
        self.cap_campo_5.setObjectName(u"cap_campo_5")
        self.cap_campo_5.setWordWrap(True)

        self.campo_lay_5.addWidget(self.cap_campo_5)

        self.txt_p_unidad = QLineEdit(DialogProducto)
        self.txt_p_unidad.setObjectName(u"txt_p_unidad")
        self.txt_p_unidad.setMaxLength(15)
        self.txt_p_unidad.setMinimumSize(QSize(0, 42))

        self.campo_lay_5.addWidget(self.txt_p_unidad)


        self.dlg_lay.addLayout(self.campo_lay_5)

        self.lbl_p_error = QLabel(DialogProducto)
        self.lbl_p_error.setObjectName(u"lbl_p_error")
        self.lbl_p_error.setWordWrap(True)

        self.dlg_lay.addWidget(self.lbl_p_error)

        self.dlg_botones = QHBoxLayout()
        self.dlg_botones.setSpacing(10)
        self.dlg_botones.setObjectName(u"dlg_botones")
        self.dlg_botones.setContentsMargins(0, 0, 0, 0)
        self.btn_p_cancelar = QPushButton(DialogProducto)
        self.btn_p_cancelar.setObjectName(u"btn_p_cancelar")
        self.btn_p_cancelar.setMinimumSize(QSize(0, 44))
        self.btn_p_cancelar.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.dlg_botones.addWidget(self.btn_p_cancelar)

        self.btn_p_guardar = QPushButton(DialogProducto)
        self.btn_p_guardar.setObjectName(u"btn_p_guardar")
        self.btn_p_guardar.setMinimumSize(QSize(0, 44))
        self.btn_p_guardar.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.dlg_botones.addWidget(self.btn_p_guardar)


        self.dlg_lay.addLayout(self.dlg_botones)


        self.retranslateUi(DialogProducto)

        QMetaObject.connectSlotsByName(DialogProducto)
    # setupUi

    def retranslateUi(self, DialogProducto):
        DialogProducto.setWindowTitle(QCoreApplication.translate("DialogProducto", u"Producto", None))
        self.lbl_dlg_titulo.setText(QCoreApplication.translate("DialogProducto", u"Agregar producto", None))
        self.lbl_dlg_titulo.setProperty(u"variant", QCoreApplication.translate("DialogProducto", u"titulo", None))
        self.cap_campo_1.setText(QCoreApplication.translate("DialogProducto", u"Nombre", None))
        self.cap_campo_1.setProperty(u"variant", QCoreApplication.translate("DialogProducto", u"caption", None))
        self.cap_campo_2.setText(QCoreApplication.translate("DialogProducto", u"Categor\u00eda", None))
        self.cap_campo_2.setProperty(u"variant", QCoreApplication.translate("DialogProducto", u"caption", None))
        self.cap_campo_3.setText(QCoreApplication.translate("DialogProducto", u"Existencia", None))
        self.cap_campo_3.setProperty(u"variant", QCoreApplication.translate("DialogProducto", u"caption", None))
        self.cap_campo_4.setText(QCoreApplication.translate("DialogProducto", u"Avisar cuando queden", None))
        self.cap_campo_4.setProperty(u"variant", QCoreApplication.translate("DialogProducto", u"caption", None))
        self.cap_campo_5.setText(QCoreApplication.translate("DialogProducto", u"Unidad (pzas, litros, frascos\u2026)", None))
        self.cap_campo_5.setProperty(u"variant", QCoreApplication.translate("DialogProducto", u"caption", None))
        self.txt_p_unidad.setText(QCoreApplication.translate("DialogProducto", u"pzas", None))
        self.lbl_p_error.setText("")
        self.lbl_p_error.setProperty(u"variant", QCoreApplication.translate("DialogProducto", u"error", None))
        self.btn_p_cancelar.setText(QCoreApplication.translate("DialogProducto", u"Cancelar", None))
        self.btn_p_cancelar.setProperty(u"variant", QCoreApplication.translate("DialogProducto", u"secundario", None))
        self.btn_p_guardar.setText(QCoreApplication.translate("DialogProducto", u"Guardar", None))
        self.btn_p_guardar.setProperty(u"variant", QCoreApplication.translate("DialogProducto", u"primary", None))
    # retranslateUi

