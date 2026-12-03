# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main.ui'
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
from PySide6.QtWidgets import (QApplication, QCalendarWidget, QFrame, QHBoxLayout,
    QHeaderView, QLabel, QLineEdit, QListWidget,
    QListWidgetItem, QMainWindow, QPushButton, QRadioButton,
    QSizePolicy, QSpacerItem, QStackedWidget, QTableWidget,
    QTableWidgetItem, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(460, 780)
        MainWindow.setMinimumSize(QSize(420, 640))
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.central_lay = QVBoxLayout(self.centralwidget)
        self.central_lay.setSpacing(0)
        self.central_lay.setObjectName(u"central_lay")
        self.central_lay.setContentsMargins(0, 0, 0, 0)
        self.stack = QStackedWidget(self.centralwidget)
        self.stack.setObjectName(u"stack")
        self.page_registro = QWidget()
        self.page_registro.setObjectName(u"page_registro")
        self.page_registro_lay = QVBoxLayout(self.page_registro)
        self.page_registro_lay.setSpacing(12)
        self.page_registro_lay.setObjectName(u"page_registro_lay")
        self.page_registro_lay.setContentsMargins(20, 14, 20, 18)
        self.sp_reg_1 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.page_registro_lay.addItem(self.sp_reg_1)

        self.lbl_logo = QLabel(self.page_registro)
        self.lbl_logo.setObjectName(u"lbl_logo")
        self.lbl_logo.setWordWrap(True)
        self.lbl_logo.setAlignment(Qt.AlignCenter)

        self.page_registro_lay.addWidget(self.lbl_logo)

        self.lbl_salon = QLabel(self.page_registro)
        self.lbl_salon.setObjectName(u"lbl_salon")
        self.lbl_salon.setWordWrap(True)
        self.lbl_salon.setAlignment(Qt.AlignCenter)

        self.page_registro_lay.addWidget(self.lbl_salon)

        self.lbl_bienvenida = QLabel(self.page_registro)
        self.lbl_bienvenida.setObjectName(u"lbl_bienvenida")
        self.lbl_bienvenida.setWordWrap(True)
        self.lbl_bienvenida.setAlignment(Qt.AlignCenter)

        self.page_registro_lay.addWidget(self.lbl_bienvenida)

        self.lbl_nombre_cap = QLabel(self.page_registro)
        self.lbl_nombre_cap.setObjectName(u"lbl_nombre_cap")
        self.lbl_nombre_cap.setWordWrap(True)

        self.page_registro_lay.addWidget(self.lbl_nombre_cap)

        self.txt_nombre = QLineEdit(self.page_registro)
        self.txt_nombre.setObjectName(u"txt_nombre")
        self.txt_nombre.setMaxLength(60)
        self.txt_nombre.setMinimumSize(QSize(0, 48))

        self.page_registro_lay.addWidget(self.txt_nombre)

        self.lbl_celular_cap = QLabel(self.page_registro)
        self.lbl_celular_cap.setObjectName(u"lbl_celular_cap")
        self.lbl_celular_cap.setWordWrap(True)

        self.page_registro_lay.addWidget(self.lbl_celular_cap)

        self.txt_celular = QLineEdit(self.page_registro)
        self.txt_celular.setObjectName(u"txt_celular")
        self.txt_celular.setMaxLength(16)
        self.txt_celular.setMinimumSize(QSize(0, 48))

        self.page_registro_lay.addWidget(self.txt_celular)

        self.lbl_error_registro = QLabel(self.page_registro)
        self.lbl_error_registro.setObjectName(u"lbl_error_registro")
        self.lbl_error_registro.setWordWrap(True)

        self.page_registro_lay.addWidget(self.lbl_error_registro)

        self.sp_reg_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.page_registro_lay.addItem(self.sp_reg_2)

        self.btn_continuar = QPushButton(self.page_registro)
        self.btn_continuar.setObjectName(u"btn_continuar")
        self.btn_continuar.setMinimumSize(QSize(0, 50))
        self.btn_continuar.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.page_registro_lay.addWidget(self.btn_continuar)

        self.btn_duena = QPushButton(self.page_registro)
        self.btn_duena.setObjectName(u"btn_duena")
        self.btn_duena.setMinimumSize(QSize(0, 36))
        self.btn_duena.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.page_registro_lay.addWidget(self.btn_duena)

        self.stack.addWidget(self.page_registro)
        self.page_servicios = QWidget()
        self.page_servicios.setObjectName(u"page_servicios")
        self.page_servicios_lay = QVBoxLayout(self.page_servicios)
        self.page_servicios_lay.setSpacing(12)
        self.page_servicios_lay.setObjectName(u"page_servicios_lay")
        self.page_servicios_lay.setContentsMargins(20, 14, 20, 18)
        self.servicios_hdr = QHBoxLayout()
        self.servicios_hdr.setSpacing(10)
        self.servicios_hdr.setObjectName(u"servicios_hdr")
        self.servicios_hdr.setContentsMargins(0, 0, 0, 0)
        self.btn_back_servicios = QPushButton(self.page_servicios)
        self.btn_back_servicios.setObjectName(u"btn_back_servicios")
        self.btn_back_servicios.setMinimumSize(QSize(0, 44))
        self.btn_back_servicios.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_back_servicios.setMaximumSize(QSize(44, 44))

        self.servicios_hdr.addWidget(self.btn_back_servicios)

        self.lbl_titulo_servicios = QLabel(self.page_servicios)
        self.lbl_titulo_servicios.setObjectName(u"lbl_titulo_servicios")
        self.lbl_titulo_servicios.setWordWrap(True)
        self.lbl_titulo_servicios.setAlignment(Qt.AlignCenter)

        self.servicios_hdr.addWidget(self.lbl_titulo_servicios)

        self.servicios_der = QLabel(self.page_servicios)
        self.servicios_der.setObjectName(u"servicios_der")
        self.servicios_der.setMinimumSize(QSize(44, 44))
        self.servicios_der.setMaximumSize(QSize(44, 44))

        self.servicios_hdr.addWidget(self.servicios_der)


        self.page_servicios_lay.addLayout(self.servicios_hdr)

        self.lbl_saludo = QLabel(self.page_servicios)
        self.lbl_saludo.setObjectName(u"lbl_saludo")
        self.lbl_saludo.setWordWrap(True)

        self.page_servicios_lay.addWidget(self.lbl_saludo)

        self.btn_srv_corte_hombre = QPushButton(self.page_servicios)
        self.btn_srv_corte_hombre.setObjectName(u"btn_srv_corte_hombre")
        self.btn_srv_corte_hombre.setMinimumSize(QSize(0, 64))
        self.btn_srv_corte_hombre.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.page_servicios_lay.addWidget(self.btn_srv_corte_hombre)

        self.btn_srv_corte_mujer = QPushButton(self.page_servicios)
        self.btn_srv_corte_mujer.setObjectName(u"btn_srv_corte_mujer")
        self.btn_srv_corte_mujer.setMinimumSize(QSize(0, 64))
        self.btn_srv_corte_mujer.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.page_servicios_lay.addWidget(self.btn_srv_corte_mujer)

        self.btn_srv_base = QPushButton(self.page_servicios)
        self.btn_srv_base.setObjectName(u"btn_srv_base")
        self.btn_srv_base.setMinimumSize(QSize(0, 64))
        self.btn_srv_base.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.page_servicios_lay.addWidget(self.btn_srv_base)

        self.btn_srv_tintes = QPushButton(self.page_servicios)
        self.btn_srv_tintes.setObjectName(u"btn_srv_tintes")
        self.btn_srv_tintes.setMinimumSize(QSize(0, 64))
        self.btn_srv_tintes.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.page_servicios_lay.addWidget(self.btn_srv_tintes)

        self.btn_srv_peinado = QPushButton(self.page_servicios)
        self.btn_srv_peinado.setObjectName(u"btn_srv_peinado")
        self.btn_srv_peinado.setMinimumSize(QSize(0, 64))
        self.btn_srv_peinado.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.page_servicios_lay.addWidget(self.btn_srv_peinado)

        self.sp_srv = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.page_servicios_lay.addItem(self.sp_srv)

        self.stack.addWidget(self.page_servicios)
        self.page_agenda = QWidget()
        self.page_agenda.setObjectName(u"page_agenda")
        self.page_agenda_lay = QVBoxLayout(self.page_agenda)
        self.page_agenda_lay.setSpacing(12)
        self.page_agenda_lay.setObjectName(u"page_agenda_lay")
        self.page_agenda_lay.setContentsMargins(20, 14, 20, 18)
        self.agenda_hdr = QHBoxLayout()
        self.agenda_hdr.setSpacing(10)
        self.agenda_hdr.setObjectName(u"agenda_hdr")
        self.agenda_hdr.setContentsMargins(0, 0, 0, 0)
        self.btn_back_agenda = QPushButton(self.page_agenda)
        self.btn_back_agenda.setObjectName(u"btn_back_agenda")
        self.btn_back_agenda.setMinimumSize(QSize(0, 44))
        self.btn_back_agenda.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_back_agenda.setMaximumSize(QSize(44, 44))

        self.agenda_hdr.addWidget(self.btn_back_agenda)

        self.lbl_titulo_agenda = QLabel(self.page_agenda)
        self.lbl_titulo_agenda.setObjectName(u"lbl_titulo_agenda")
        self.lbl_titulo_agenda.setWordWrap(True)
        self.lbl_titulo_agenda.setAlignment(Qt.AlignCenter)

        self.agenda_hdr.addWidget(self.lbl_titulo_agenda)

        self.agenda_der = QLabel(self.page_agenda)
        self.agenda_der.setObjectName(u"agenda_der")
        self.agenda_der.setMinimumSize(QSize(44, 44))
        self.agenda_der.setMaximumSize(QSize(44, 44))

        self.agenda_hdr.addWidget(self.agenda_der)


        self.page_agenda_lay.addLayout(self.agenda_hdr)

        self.cal_fecha = QCalendarWidget(self.page_agenda)
        self.cal_fecha.setObjectName(u"cal_fecha")
        self.cal_fecha.setGridVisible(False)

        self.page_agenda_lay.addWidget(self.cal_fecha)

        self.lbl_horarios_cap = QLabel(self.page_agenda)
        self.lbl_horarios_cap.setObjectName(u"lbl_horarios_cap")
        self.lbl_horarios_cap.setWordWrap(True)

        self.page_agenda_lay.addWidget(self.lbl_horarios_cap)

        self.lst_horarios = QListWidget(self.page_agenda)
        self.lst_horarios.setObjectName(u"lst_horarios")
        self.lst_horarios.setMinimumSize(QSize(0, 120))

        self.page_agenda_lay.addWidget(self.lst_horarios)

        self.btn_siguiente = QPushButton(self.page_agenda)
        self.btn_siguiente.setObjectName(u"btn_siguiente")
        self.btn_siguiente.setMinimumSize(QSize(0, 50))
        self.btn_siguiente.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_siguiente.setEnabled(False)

        self.page_agenda_lay.addWidget(self.btn_siguiente)

        self.stack.addWidget(self.page_agenda)
        self.page_confirm_corte = QWidget()
        self.page_confirm_corte.setObjectName(u"page_confirm_corte")
        self.page_confirm_corte_lay = QVBoxLayout(self.page_confirm_corte)
        self.page_confirm_corte_lay.setSpacing(12)
        self.page_confirm_corte_lay.setObjectName(u"page_confirm_corte_lay")
        self.page_confirm_corte_lay.setContentsMargins(20, 14, 20, 18)
        self.confirm_corte_hdr = QHBoxLayout()
        self.confirm_corte_hdr.setSpacing(10)
        self.confirm_corte_hdr.setObjectName(u"confirm_corte_hdr")
        self.confirm_corte_hdr.setContentsMargins(0, 0, 0, 0)
        self.btn_back_confirm_corte = QPushButton(self.page_confirm_corte)
        self.btn_back_confirm_corte.setObjectName(u"btn_back_confirm_corte")
        self.btn_back_confirm_corte.setMinimumSize(QSize(0, 44))
        self.btn_back_confirm_corte.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_back_confirm_corte.setMaximumSize(QSize(44, 44))

        self.confirm_corte_hdr.addWidget(self.btn_back_confirm_corte)

        self.lbl_titulo_confirm_corte = QLabel(self.page_confirm_corte)
        self.lbl_titulo_confirm_corte.setObjectName(u"lbl_titulo_confirm_corte")
        self.lbl_titulo_confirm_corte.setWordWrap(True)
        self.lbl_titulo_confirm_corte.setAlignment(Qt.AlignCenter)

        self.confirm_corte_hdr.addWidget(self.lbl_titulo_confirm_corte)

        self.confirm_corte_der = QLabel(self.page_confirm_corte)
        self.confirm_corte_der.setObjectName(u"confirm_corte_der")
        self.confirm_corte_der.setMinimumSize(QSize(44, 44))
        self.confirm_corte_der.setMaximumSize(QSize(44, 44))

        self.confirm_corte_hdr.addWidget(self.confirm_corte_der)


        self.page_confirm_corte_lay.addLayout(self.confirm_corte_hdr)

        self.card_corte = QFrame(self.page_confirm_corte)
        self.card_corte.setObjectName(u"card_corte")
        self.card_corte_lay = QVBoxLayout(self.card_corte)
        self.card_corte_lay.setSpacing(8)
        self.card_corte_lay.setObjectName(u"card_corte_lay")
        self.card_corte_lay.setContentsMargins(16, 14, 16, 14)
        self.lbl_corte_resumen = QLabel(self.card_corte)
        self.lbl_corte_resumen.setObjectName(u"lbl_corte_resumen")
        self.lbl_corte_resumen.setWordWrap(True)
        self.lbl_corte_resumen.setTextFormat(Qt.RichText)

        self.card_corte_lay.addWidget(self.lbl_corte_resumen)

        self.lbl_costo_corte_cap = QLabel(self.card_corte)
        self.lbl_costo_corte_cap.setObjectName(u"lbl_costo_corte_cap")
        self.lbl_costo_corte_cap.setWordWrap(True)

        self.card_corte_lay.addWidget(self.lbl_costo_corte_cap)

        self.lbl_costo_corte = QLabel(self.card_corte)
        self.lbl_costo_corte.setObjectName(u"lbl_costo_corte")
        self.lbl_costo_corte.setWordWrap(True)

        self.card_corte_lay.addWidget(self.lbl_costo_corte)


        self.page_confirm_corte_lay.addWidget(self.card_corte)

        self.sp_corte = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.page_confirm_corte_lay.addItem(self.sp_corte)

        self.btn_confirmar_corte = QPushButton(self.page_confirm_corte)
        self.btn_confirmar_corte.setObjectName(u"btn_confirmar_corte")
        self.btn_confirmar_corte.setMinimumSize(QSize(0, 50))
        self.btn_confirmar_corte.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.page_confirm_corte_lay.addWidget(self.btn_confirmar_corte)

        self.stack.addWidget(self.page_confirm_corte)
        self.page_tintes = QWidget()
        self.page_tintes.setObjectName(u"page_tintes")
        self.page_tintes_lay = QVBoxLayout(self.page_tintes)
        self.page_tintes_lay.setSpacing(12)
        self.page_tintes_lay.setObjectName(u"page_tintes_lay")
        self.page_tintes_lay.setContentsMargins(20, 14, 20, 18)
        self.tintes_hdr = QHBoxLayout()
        self.tintes_hdr.setSpacing(10)
        self.tintes_hdr.setObjectName(u"tintes_hdr")
        self.tintes_hdr.setContentsMargins(0, 0, 0, 0)
        self.btn_back_tintes = QPushButton(self.page_tintes)
        self.btn_back_tintes.setObjectName(u"btn_back_tintes")
        self.btn_back_tintes.setMinimumSize(QSize(0, 44))
        self.btn_back_tintes.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_back_tintes.setMaximumSize(QSize(44, 44))

        self.tintes_hdr.addWidget(self.btn_back_tintes)

        self.lbl_titulo_tintes = QLabel(self.page_tintes)
        self.lbl_titulo_tintes.setObjectName(u"lbl_titulo_tintes")
        self.lbl_titulo_tintes.setWordWrap(True)
        self.lbl_titulo_tintes.setAlignment(Qt.AlignCenter)

        self.tintes_hdr.addWidget(self.lbl_titulo_tintes)

        self.tintes_der = QLabel(self.page_tintes)
        self.tintes_der.setObjectName(u"tintes_der")
        self.tintes_der.setMinimumSize(QSize(44, 44))
        self.tintes_der.setMaximumSize(QSize(44, 44))

        self.tintes_hdr.addWidget(self.tintes_der)


        self.page_tintes_lay.addLayout(self.tintes_hdr)

        self.lst_tintes = QListWidget(self.page_tintes)
        self.lst_tintes.setObjectName(u"lst_tintes")
        self.lst_tintes.setMinimumSize(QSize(0, 260))

        self.page_tintes_lay.addWidget(self.lst_tintes)

        self.card_tinte = QFrame(self.page_tintes)
        self.card_tinte.setObjectName(u"card_tinte")
        self.card_tinte_lay = QVBoxLayout(self.card_tinte)
        self.card_tinte_lay.setSpacing(8)
        self.card_tinte_lay.setObjectName(u"card_tinte_lay")
        self.card_tinte_lay.setContentsMargins(16, 14, 16, 14)
        self.lbl_tinte_resumen = QLabel(self.card_tinte)
        self.lbl_tinte_resumen.setObjectName(u"lbl_tinte_resumen")
        self.lbl_tinte_resumen.setWordWrap(True)
        self.lbl_tinte_resumen.setTextFormat(Qt.RichText)

        self.card_tinte_lay.addWidget(self.lbl_tinte_resumen)


        self.page_tintes_lay.addWidget(self.card_tinte)

        self.btn_confirmar_tinte = QPushButton(self.page_tintes)
        self.btn_confirmar_tinte.setObjectName(u"btn_confirmar_tinte")
        self.btn_confirmar_tinte.setMinimumSize(QSize(0, 50))
        self.btn_confirmar_tinte.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_confirmar_tinte.setEnabled(False)

        self.page_tintes_lay.addWidget(self.btn_confirmar_tinte)

        self.stack.addWidget(self.page_tintes)
        self.page_peinado_express = QWidget()
        self.page_peinado_express.setObjectName(u"page_peinado_express")
        self.page_peinado_express_lay = QVBoxLayout(self.page_peinado_express)
        self.page_peinado_express_lay.setSpacing(12)
        self.page_peinado_express_lay.setObjectName(u"page_peinado_express_lay")
        self.page_peinado_express_lay.setContentsMargins(20, 14, 20, 18)
        self.peinado_express_hdr = QHBoxLayout()
        self.peinado_express_hdr.setSpacing(10)
        self.peinado_express_hdr.setObjectName(u"peinado_express_hdr")
        self.peinado_express_hdr.setContentsMargins(0, 0, 0, 0)
        self.btn_back_peinado_express = QPushButton(self.page_peinado_express)
        self.btn_back_peinado_express.setObjectName(u"btn_back_peinado_express")
        self.btn_back_peinado_express.setMinimumSize(QSize(0, 44))
        self.btn_back_peinado_express.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_back_peinado_express.setMaximumSize(QSize(44, 44))

        self.peinado_express_hdr.addWidget(self.btn_back_peinado_express)

        self.lbl_titulo_peinado_express = QLabel(self.page_peinado_express)
        self.lbl_titulo_peinado_express.setObjectName(u"lbl_titulo_peinado_express")
        self.lbl_titulo_peinado_express.setWordWrap(True)
        self.lbl_titulo_peinado_express.setAlignment(Qt.AlignCenter)

        self.peinado_express_hdr.addWidget(self.lbl_titulo_peinado_express)

        self.peinado_express_der = QLabel(self.page_peinado_express)
        self.peinado_express_der.setObjectName(u"peinado_express_der")
        self.peinado_express_der.setMinimumSize(QSize(44, 44))
        self.peinado_express_der.setMaximumSize(QSize(44, 44))

        self.peinado_express_hdr.addWidget(self.peinado_express_der)


        self.page_peinado_express_lay.addLayout(self.peinado_express_hdr)

        self.lbl_peinado_info = QLabel(self.page_peinado_express)
        self.lbl_peinado_info.setObjectName(u"lbl_peinado_info")
        self.lbl_peinado_info.setWordWrap(True)

        self.page_peinado_express_lay.addWidget(self.lbl_peinado_info)

        self.card_alaciado = QFrame(self.page_peinado_express)
        self.card_alaciado.setObjectName(u"card_alaciado")
        self.card_alaciado_lay = QVBoxLayout(self.card_alaciado)
        self.card_alaciado_lay.setSpacing(8)
        self.card_alaciado_lay.setObjectName(u"card_alaciado_lay")
        self.card_alaciado_lay.setContentsMargins(16, 14, 16, 14)
        self.rb_alaciado = QRadioButton(self.card_alaciado)
        self.rb_alaciado.setObjectName(u"rb_alaciado")

        self.card_alaciado_lay.addWidget(self.rb_alaciado)

        self.lbl_alaciado_det = QLabel(self.card_alaciado)
        self.lbl_alaciado_det.setObjectName(u"lbl_alaciado_det")
        self.lbl_alaciado_det.setWordWrap(True)

        self.card_alaciado_lay.addWidget(self.lbl_alaciado_det)


        self.page_peinado_express_lay.addWidget(self.card_alaciado)

        self.card_rizos = QFrame(self.page_peinado_express)
        self.card_rizos.setObjectName(u"card_rizos")
        self.card_rizos_lay = QVBoxLayout(self.card_rizos)
        self.card_rizos_lay.setSpacing(8)
        self.card_rizos_lay.setObjectName(u"card_rizos_lay")
        self.card_rizos_lay.setContentsMargins(16, 14, 16, 14)
        self.rb_rizos = QRadioButton(self.card_rizos)
        self.rb_rizos.setObjectName(u"rb_rizos")

        self.card_rizos_lay.addWidget(self.rb_rizos)

        self.lbl_rizos_det = QLabel(self.card_rizos)
        self.lbl_rizos_det.setObjectName(u"lbl_rizos_det")
        self.lbl_rizos_det.setWordWrap(True)

        self.card_rizos_lay.addWidget(self.lbl_rizos_det)


        self.page_peinado_express_lay.addWidget(self.card_rizos)

        self.card_peinado = QFrame(self.page_peinado_express)
        self.card_peinado.setObjectName(u"card_peinado")
        self.card_peinado_lay = QVBoxLayout(self.card_peinado)
        self.card_peinado_lay.setSpacing(8)
        self.card_peinado_lay.setObjectName(u"card_peinado_lay")
        self.card_peinado_lay.setContentsMargins(16, 14, 16, 14)
        self.lbl_peinado_resumen = QLabel(self.card_peinado)
        self.lbl_peinado_resumen.setObjectName(u"lbl_peinado_resumen")
        self.lbl_peinado_resumen.setWordWrap(True)
        self.lbl_peinado_resumen.setTextFormat(Qt.RichText)

        self.card_peinado_lay.addWidget(self.lbl_peinado_resumen)


        self.page_peinado_express_lay.addWidget(self.card_peinado)

        self.sp_peinado = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.page_peinado_express_lay.addItem(self.sp_peinado)

        self.btn_confirmar_peinado = QPushButton(self.page_peinado_express)
        self.btn_confirmar_peinado.setObjectName(u"btn_confirmar_peinado")
        self.btn_confirmar_peinado.setMinimumSize(QSize(0, 50))
        self.btn_confirmar_peinado.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_confirmar_peinado.setEnabled(False)

        self.page_peinado_express_lay.addWidget(self.btn_confirmar_peinado)

        self.stack.addWidget(self.page_peinado_express)
        self.page_base_cabello = QWidget()
        self.page_base_cabello.setObjectName(u"page_base_cabello")
        self.page_base_cabello_lay = QVBoxLayout(self.page_base_cabello)
        self.page_base_cabello_lay.setSpacing(12)
        self.page_base_cabello_lay.setObjectName(u"page_base_cabello_lay")
        self.page_base_cabello_lay.setContentsMargins(20, 14, 20, 18)
        self.base_cabello_hdr = QHBoxLayout()
        self.base_cabello_hdr.setSpacing(10)
        self.base_cabello_hdr.setObjectName(u"base_cabello_hdr")
        self.base_cabello_hdr.setContentsMargins(0, 0, 0, 0)
        self.btn_back_base_cabello = QPushButton(self.page_base_cabello)
        self.btn_back_base_cabello.setObjectName(u"btn_back_base_cabello")
        self.btn_back_base_cabello.setMinimumSize(QSize(0, 44))
        self.btn_back_base_cabello.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_back_base_cabello.setMaximumSize(QSize(44, 44))

        self.base_cabello_hdr.addWidget(self.btn_back_base_cabello)

        self.lbl_titulo_base_cabello = QLabel(self.page_base_cabello)
        self.lbl_titulo_base_cabello.setObjectName(u"lbl_titulo_base_cabello")
        self.lbl_titulo_base_cabello.setWordWrap(True)
        self.lbl_titulo_base_cabello.setAlignment(Qt.AlignCenter)

        self.base_cabello_hdr.addWidget(self.lbl_titulo_base_cabello)

        self.base_cabello_der = QLabel(self.page_base_cabello)
        self.base_cabello_der.setObjectName(u"base_cabello_der")
        self.base_cabello_der.setMinimumSize(QSize(44, 44))
        self.base_cabello_der.setMaximumSize(QSize(44, 44))

        self.base_cabello_hdr.addWidget(self.base_cabello_der)


        self.page_base_cabello_lay.addLayout(self.base_cabello_hdr)

        self.card_rango = QFrame(self.page_base_cabello)
        self.card_rango.setObjectName(u"card_rango")
        self.card_rango_lay = QVBoxLayout(self.card_rango)
        self.card_rango_lay.setSpacing(8)
        self.card_rango_lay.setObjectName(u"card_rango_lay")
        self.card_rango_lay.setContentsMargins(16, 14, 16, 14)
        self.lbl_rango_cap = QLabel(self.card_rango)
        self.lbl_rango_cap.setObjectName(u"lbl_rango_cap")
        self.lbl_rango_cap.setWordWrap(True)
        self.lbl_rango_cap.setAlignment(Qt.AlignCenter)

        self.card_rango_lay.addWidget(self.lbl_rango_cap)

        self.lbl_rango_precio = QLabel(self.card_rango)
        self.lbl_rango_precio.setObjectName(u"lbl_rango_precio")
        self.lbl_rango_precio.setWordWrap(True)
        self.lbl_rango_precio.setAlignment(Qt.AlignCenter)

        self.card_rango_lay.addWidget(self.lbl_rango_precio)

        self.lbl_rango_nota = QLabel(self.card_rango)
        self.lbl_rango_nota.setObjectName(u"lbl_rango_nota")
        self.lbl_rango_nota.setWordWrap(True)
        self.lbl_rango_nota.setAlignment(Qt.AlignCenter)

        self.card_rango_lay.addWidget(self.lbl_rango_nota)


        self.page_base_cabello_lay.addWidget(self.card_rango)

        self.card_base = QFrame(self.page_base_cabello)
        self.card_base.setObjectName(u"card_base")
        self.card_base_lay = QVBoxLayout(self.card_base)
        self.card_base_lay.setSpacing(8)
        self.card_base_lay.setObjectName(u"card_base_lay")
        self.card_base_lay.setContentsMargins(16, 14, 16, 14)
        self.lbl_base_resumen = QLabel(self.card_base)
        self.lbl_base_resumen.setObjectName(u"lbl_base_resumen")
        self.lbl_base_resumen.setWordWrap(True)
        self.lbl_base_resumen.setTextFormat(Qt.RichText)

        self.card_base_lay.addWidget(self.lbl_base_resumen)


        self.page_base_cabello_lay.addWidget(self.card_base)

        self.sp_base = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.page_base_cabello_lay.addItem(self.sp_base)

        self.btn_confirmar_base = QPushButton(self.page_base_cabello)
        self.btn_confirmar_base.setObjectName(u"btn_confirmar_base")
        self.btn_confirmar_base.setMinimumSize(QSize(0, 50))
        self.btn_confirmar_base.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.page_base_cabello_lay.addWidget(self.btn_confirmar_base)

        self.stack.addWidget(self.page_base_cabello)
        self.page_exito = QWidget()
        self.page_exito.setObjectName(u"page_exito")
        self.page_exito_lay = QVBoxLayout(self.page_exito)
        self.page_exito_lay.setSpacing(12)
        self.page_exito_lay.setObjectName(u"page_exito_lay")
        self.page_exito_lay.setContentsMargins(20, 14, 20, 18)
        self.sp_ex_1 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.page_exito_lay.addItem(self.sp_ex_1)

        self.lbl_check = QLabel(self.page_exito)
        self.lbl_check.setObjectName(u"lbl_check")
        self.lbl_check.setWordWrap(True)
        self.lbl_check.setAlignment(Qt.AlignCenter)

        self.page_exito_lay.addWidget(self.lbl_check)

        self.lbl_exito_titulo = QLabel(self.page_exito)
        self.lbl_exito_titulo.setObjectName(u"lbl_exito_titulo")
        self.lbl_exito_titulo.setWordWrap(True)
        self.lbl_exito_titulo.setAlignment(Qt.AlignCenter)

        self.page_exito_lay.addWidget(self.lbl_exito_titulo)

        self.lbl_exito_sub = QLabel(self.page_exito)
        self.lbl_exito_sub.setObjectName(u"lbl_exito_sub")
        self.lbl_exito_sub.setWordWrap(True)
        self.lbl_exito_sub.setAlignment(Qt.AlignCenter)

        self.page_exito_lay.addWidget(self.lbl_exito_sub)

        self.card_exito = QFrame(self.page_exito)
        self.card_exito.setObjectName(u"card_exito")
        self.card_exito_lay = QVBoxLayout(self.card_exito)
        self.card_exito_lay.setSpacing(8)
        self.card_exito_lay.setObjectName(u"card_exito_lay")
        self.card_exito_lay.setContentsMargins(16, 14, 16, 14)
        self.lbl_exito_detalle = QLabel(self.card_exito)
        self.lbl_exito_detalle.setObjectName(u"lbl_exito_detalle")
        self.lbl_exito_detalle.setWordWrap(True)
        self.lbl_exito_detalle.setTextFormat(Qt.RichText)

        self.card_exito_lay.addWidget(self.lbl_exito_detalle)


        self.page_exito_lay.addWidget(self.card_exito)

        self.sp_ex_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.page_exito_lay.addItem(self.sp_ex_2)

        self.btn_otra_cita = QPushButton(self.page_exito)
        self.btn_otra_cita.setObjectName(u"btn_otra_cita")
        self.btn_otra_cita.setMinimumSize(QSize(0, 50))
        self.btn_otra_cita.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.page_exito_lay.addWidget(self.btn_otra_cita)

        self.stack.addWidget(self.page_exito)
        self.page_duena = QWidget()
        self.page_duena.setObjectName(u"page_duena")
        self.page_duena_lay = QVBoxLayout(self.page_duena)
        self.page_duena_lay.setSpacing(12)
        self.page_duena_lay.setObjectName(u"page_duena_lay")
        self.page_duena_lay.setContentsMargins(20, 14, 20, 18)
        self.duena_barra = QHBoxLayout()
        self.duena_barra.setSpacing(10)
        self.duena_barra.setObjectName(u"duena_barra")
        self.duena_barra.setContentsMargins(0, 0, 0, 0)
        self.lbl_fecha_hoy = QLabel(self.page_duena)
        self.lbl_fecha_hoy.setObjectName(u"lbl_fecha_hoy")
        self.lbl_fecha_hoy.setWordWrap(True)

        self.duena_barra.addWidget(self.lbl_fecha_hoy)

        self.btn_gestionar_productos = QPushButton(self.page_duena)
        self.btn_gestionar_productos.setObjectName(u"btn_gestionar_productos")
        self.btn_gestionar_productos.setMinimumSize(QSize(0, 40))
        self.btn_gestionar_productos.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.duena_barra.addWidget(self.btn_gestionar_productos)

        self.btn_salir_duena = QPushButton(self.page_duena)
        self.btn_salir_duena.setObjectName(u"btn_salir_duena")
        self.btn_salir_duena.setMinimumSize(QSize(0, 40))
        self.btn_salir_duena.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.duena_barra.addWidget(self.btn_salir_duena)


        self.page_duena_lay.addLayout(self.duena_barra)

        self.lbl_aviso_frame = QFrame(self.page_duena)
        self.lbl_aviso_frame.setObjectName(u"lbl_aviso_frame")
        self.aviso_lay = QVBoxLayout(self.lbl_aviso_frame)
        self.aviso_lay.setSpacing(6)
        self.aviso_lay.setObjectName(u"aviso_lay")
        self.aviso_lay.setContentsMargins(14, 10, 14, 10)
        self.lbl_aviso_agotado = QLabel(self.lbl_aviso_frame)
        self.lbl_aviso_agotado.setObjectName(u"lbl_aviso_agotado")
        self.lbl_aviso_agotado.setWordWrap(True)

        self.aviso_lay.addWidget(self.lbl_aviso_agotado)

        self.lst_agotados = QListWidget(self.lbl_aviso_frame)
        self.lst_agotados.setObjectName(u"lst_agotados")
        self.lst_agotados.setMaximumSize(QSize(16777215, 110))

        self.aviso_lay.addWidget(self.lst_agotados)


        self.page_duena_lay.addWidget(self.lbl_aviso_frame)

        self.lbl_citas_cap = QLabel(self.page_duena)
        self.lbl_citas_cap.setObjectName(u"lbl_citas_cap")
        self.lbl_citas_cap.setWordWrap(True)

        self.page_duena_lay.addWidget(self.lbl_citas_cap)

        self.tbl_citas = QTableWidget(self.page_duena)
        self.tbl_citas.setObjectName(u"tbl_citas")
        self.tbl_citas.setMinimumSize(QSize(0, 150))

        self.page_duena_lay.addWidget(self.tbl_citas)

        self.btn_cancelar_cita = QPushButton(self.page_duena)
        self.btn_cancelar_cita.setObjectName(u"btn_cancelar_cita")
        self.btn_cancelar_cita.setMinimumSize(QSize(0, 38))
        self.btn_cancelar_cita.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.page_duena_lay.addWidget(self.btn_cancelar_cita)

        self.lbl_prod_cap = QLabel(self.page_duena)
        self.lbl_prod_cap.setObjectName(u"lbl_prod_cap")
        self.lbl_prod_cap.setWordWrap(True)

        self.page_duena_lay.addWidget(self.lbl_prod_cap)

        self.tbl_prod_resumen = QTableWidget(self.page_duena)
        self.tbl_prod_resumen.setObjectName(u"tbl_prod_resumen")
        self.tbl_prod_resumen.setMinimumSize(QSize(0, 150))

        self.page_duena_lay.addWidget(self.tbl_prod_resumen)

        self.stack.addWidget(self.page_duena)
        self.page_productos = QWidget()
        self.page_productos.setObjectName(u"page_productos")
        self.page_productos_lay = QVBoxLayout(self.page_productos)
        self.page_productos_lay.setSpacing(12)
        self.page_productos_lay.setObjectName(u"page_productos_lay")
        self.page_productos_lay.setContentsMargins(20, 14, 20, 18)
        self.productos_hdr = QHBoxLayout()
        self.productos_hdr.setSpacing(10)
        self.productos_hdr.setObjectName(u"productos_hdr")
        self.productos_hdr.setContentsMargins(0, 0, 0, 0)
        self.btn_back_productos = QPushButton(self.page_productos)
        self.btn_back_productos.setObjectName(u"btn_back_productos")
        self.btn_back_productos.setMinimumSize(QSize(0, 44))
        self.btn_back_productos.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_back_productos.setMaximumSize(QSize(44, 44))

        self.productos_hdr.addWidget(self.btn_back_productos)

        self.lbl_titulo_productos = QLabel(self.page_productos)
        self.lbl_titulo_productos.setObjectName(u"lbl_titulo_productos")
        self.lbl_titulo_productos.setWordWrap(True)
        self.lbl_titulo_productos.setAlignment(Qt.AlignCenter)

        self.productos_hdr.addWidget(self.lbl_titulo_productos)

        self.productos_der = QLabel(self.page_productos)
        self.productos_der.setObjectName(u"productos_der")
        self.productos_der.setMinimumSize(QSize(44, 44))
        self.productos_der.setMaximumSize(QSize(44, 44))

        self.productos_hdr.addWidget(self.productos_der)


        self.page_productos_lay.addLayout(self.productos_hdr)

        self.prod_barra = QHBoxLayout()
        self.prod_barra.setSpacing(10)
        self.prod_barra.setObjectName(u"prod_barra")
        self.prod_barra.setContentsMargins(0, 0, 0, 0)
        self.txt_buscar = QLineEdit(self.page_productos)
        self.txt_buscar.setObjectName(u"txt_buscar")
        self.txt_buscar.setMinimumSize(QSize(0, 42))

        self.prod_barra.addWidget(self.txt_buscar)

        self.btn_agregar = QPushButton(self.page_productos)
        self.btn_agregar.setObjectName(u"btn_agregar")
        self.btn_agregar.setMinimumSize(QSize(0, 42))
        self.btn_agregar.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.prod_barra.addWidget(self.btn_agregar)

        self.btn_editar = QPushButton(self.page_productos)
        self.btn_editar.setObjectName(u"btn_editar")
        self.btn_editar.setMinimumSize(QSize(0, 42))
        self.btn_editar.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.prod_barra.addWidget(self.btn_editar)

        self.btn_eliminar = QPushButton(self.page_productos)
        self.btn_eliminar.setObjectName(u"btn_eliminar")
        self.btn_eliminar.setMinimumSize(QSize(0, 42))
        self.btn_eliminar.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.prod_barra.addWidget(self.btn_eliminar)


        self.page_productos_lay.addLayout(self.prod_barra)

        self.tbl_productos = QTableWidget(self.page_productos)
        self.tbl_productos.setObjectName(u"tbl_productos")

        self.page_productos_lay.addWidget(self.tbl_productos)

        self.stack.addWidget(self.page_productos)

        self.central_lay.addWidget(self.stack)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Agenda del sal\u00f3n", None))
        self.lbl_logo.setText(QCoreApplication.translate("MainWindow", u"\u2726", None))
        self.lbl_logo.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"logo", None))
        self.lbl_salon.setText(QCoreApplication.translate("MainWindow", u"Mi Sal\u00f3n de Belleza", None))
        self.lbl_salon.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"hero", None))
        self.lbl_bienvenida.setText(QCoreApplication.translate("MainWindow", u"Agenda tu cita en menos de un minuto.", None))
        self.lbl_bienvenida.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"suave", None))
        self.lbl_nombre_cap.setText(QCoreApplication.translate("MainWindow", u"Nombre", None))
        self.lbl_nombre_cap.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"caption", None))
        self.txt_nombre.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Tu nombre", None))
        self.lbl_celular_cap.setText(QCoreApplication.translate("MainWindow", u"N\u00famero celular", None))
        self.lbl_celular_cap.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"caption", None))
        self.txt_celular.setPlaceholderText(QCoreApplication.translate("MainWindow", u"10 d\u00edgitos", None))
        self.lbl_error_registro.setText("")
        self.lbl_error_registro.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"error", None))
        self.btn_continuar.setText(QCoreApplication.translate("MainWindow", u"Continuar", None))
        self.btn_continuar.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"primary", None))
        self.btn_duena.setText(QCoreApplication.translate("MainWindow", u"Soy la due\u00f1a \u00b7 Entrar al panel", None))
        self.btn_duena.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"link", None))
        self.btn_back_servicios.setText(QCoreApplication.translate("MainWindow", u"\u2039", None))
        self.btn_back_servicios.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"back", None))
        self.lbl_titulo_servicios.setText(QCoreApplication.translate("MainWindow", u"Nuestros servicios", None))
        self.lbl_titulo_servicios.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"titulo", None))
        self.lbl_saludo.setText(QCoreApplication.translate("MainWindow", u"\u00bfQu\u00e9 servicio quieres?", None))
        self.lbl_saludo.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"suave", None))
        self.btn_srv_corte_hombre.setText(QCoreApplication.translate("MainWindow", u"Corte de cabello hombre", None))
        self.btn_srv_corte_hombre.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"servicio", None))
        self.btn_srv_corte_mujer.setText(QCoreApplication.translate("MainWindow", u"Corte de cabello mujer", None))
        self.btn_srv_corte_mujer.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"servicio", None))
        self.btn_srv_base.setText(QCoreApplication.translate("MainWindow", u"Base de cabello (rizos permanentes)", None))
        self.btn_srv_base.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"servicio", None))
        self.btn_srv_tintes.setText(QCoreApplication.translate("MainWindow", u"Tintes", None))
        self.btn_srv_tintes.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"servicio", None))
        self.btn_srv_peinado.setText(QCoreApplication.translate("MainWindow", u"Peinado express", None))
        self.btn_srv_peinado.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"servicio", None))
        self.btn_back_agenda.setText(QCoreApplication.translate("MainWindow", u"\u2039", None))
        self.btn_back_agenda.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"back", None))
        self.lbl_titulo_agenda.setText(QCoreApplication.translate("MainWindow", u"D\u00eda y hora", None))
        self.lbl_titulo_agenda.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"titulo", None))
        self.lbl_horarios_cap.setText(QCoreApplication.translate("MainWindow", u"Horarios disponibles", None))
        self.lbl_horarios_cap.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"subtitulo", None))
        self.btn_siguiente.setText(QCoreApplication.translate("MainWindow", u"Siguiente", None))
        self.btn_siguiente.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"primary", None))
        self.btn_back_confirm_corte.setText(QCoreApplication.translate("MainWindow", u"\u2039", None))
        self.btn_back_confirm_corte.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"back", None))
        self.lbl_titulo_confirm_corte.setText(QCoreApplication.translate("MainWindow", u"Confirmar cita", None))
        self.lbl_titulo_confirm_corte.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"titulo", None))
        self.card_corte.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"card", None))
        self.lbl_corte_resumen.setText("")
        self.lbl_costo_corte_cap.setText(QCoreApplication.translate("MainWindow", u"Costo del corte", None))
        self.lbl_costo_corte_cap.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"caption", None))
        self.lbl_costo_corte.setText(QCoreApplication.translate("MainWindow", u"$0", None))
        self.lbl_costo_corte.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"precio", None))
        self.btn_confirmar_corte.setText(QCoreApplication.translate("MainWindow", u"Confirmar cita", None))
        self.btn_confirmar_corte.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"primary", None))
        self.btn_back_tintes.setText(QCoreApplication.translate("MainWindow", u"\u2039", None))
        self.btn_back_tintes.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"back", None))
        self.lbl_titulo_tintes.setText(QCoreApplication.translate("MainWindow", u"Elige tu tonalidad", None))
        self.lbl_titulo_tintes.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"titulo", None))
        self.card_tinte.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"card", None))
        self.lbl_tinte_resumen.setText("")
        self.btn_confirmar_tinte.setText(QCoreApplication.translate("MainWindow", u"Confirmar cita", None))
        self.btn_confirmar_tinte.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"primary", None))
        self.btn_back_peinado_express.setText(QCoreApplication.translate("MainWindow", u"\u2039", None))
        self.btn_back_peinado_express.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"back", None))
        self.lbl_titulo_peinado_express.setText(QCoreApplication.translate("MainWindow", u"Peinado express", None))
        self.lbl_titulo_peinado_express.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"titulo", None))
        self.lbl_peinado_info.setText(QCoreApplication.translate("MainWindow", u"Elige una opci\u00f3n:", None))
        self.lbl_peinado_info.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"suave", None))
        self.card_alaciado.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"card", None))
        self.rb_alaciado.setText(QCoreApplication.translate("MainWindow", u"Alaciado", None))
        self.lbl_alaciado_det.setText("")
        self.lbl_alaciado_det.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"suave", None))
        self.card_rizos.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"card", None))
        self.rb_rizos.setText(QCoreApplication.translate("MainWindow", u"Rizos", None))
        self.lbl_rizos_det.setText("")
        self.lbl_rizos_det.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"suave", None))
        self.card_peinado.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"card", None))
        self.lbl_peinado_resumen.setText("")
        self.btn_confirmar_peinado.setText(QCoreApplication.translate("MainWindow", u"Confirmar cita", None))
        self.btn_confirmar_peinado.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"primary", None))
        self.btn_back_base_cabello.setText(QCoreApplication.translate("MainWindow", u"\u2039", None))
        self.btn_back_base_cabello.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"back", None))
        self.lbl_titulo_base_cabello.setText(QCoreApplication.translate("MainWindow", u"Base de cabello", None))
        self.lbl_titulo_base_cabello.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"titulo", None))
        self.card_rango.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"card", None))
        self.lbl_rango_cap.setText(QCoreApplication.translate("MainWindow", u"Rizos permanentes \u00b7 precio", None))
        self.lbl_rango_cap.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"caption", None))
        self.lbl_rango_precio.setText(QCoreApplication.translate("MainWindow", u"\u2014", None))
        self.lbl_rango_precio.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"precio", None))
        self.lbl_rango_nota.setText(QCoreApplication.translate("MainWindow", u"El precio final depende del largo y la densidad de tu cabello.", None))
        self.lbl_rango_nota.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"suave", None))
        self.card_base.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"card", None))
        self.lbl_base_resumen.setText("")
        self.btn_confirmar_base.setText(QCoreApplication.translate("MainWindow", u"Confirmar cita", None))
        self.btn_confirmar_base.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"primary", None))
        self.lbl_check.setText(QCoreApplication.translate("MainWindow", u"\u2713", None))
        self.lbl_check.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"check", None))
        self.lbl_exito_titulo.setText(QCoreApplication.translate("MainWindow", u"\u00a1Cita confirmada!", None))
        self.lbl_exito_titulo.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"hero", None))
        self.lbl_exito_sub.setText(QCoreApplication.translate("MainWindow", u"Te esperamos. Guarda estos datos.", None))
        self.lbl_exito_sub.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"suave", None))
        self.card_exito.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"card", None))
        self.lbl_exito_detalle.setText("")
        self.btn_otra_cita.setText(QCoreApplication.translate("MainWindow", u"Agendar otra cita", None))
        self.btn_otra_cita.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"primary", None))
        self.lbl_fecha_hoy.setText("")
        self.lbl_fecha_hoy.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"suave", None))
        self.btn_gestionar_productos.setText(QCoreApplication.translate("MainWindow", u"Gestionar productos", None))
        self.btn_gestionar_productos.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"primary", None))
        self.btn_salir_duena.setText(QCoreApplication.translate("MainWindow", u"Salir", None))
        self.btn_salir_duena.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"secundario", None))
        self.lbl_aviso_frame.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"alert", None))
        self.lbl_aviso_agotado.setText(QCoreApplication.translate("MainWindow", u"\u26a0 Ya no hay inventario disponible", None))
        self.lbl_aviso_agotado.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"alert_titulo", None))
        self.lst_agotados.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"alert", None))
        self.lbl_citas_cap.setText(QCoreApplication.translate("MainWindow", u"Citas de hoy", None))
        self.lbl_citas_cap.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"subtitulo", None))
        self.btn_cancelar_cita.setText(QCoreApplication.translate("MainWindow", u"Cancelar cita seleccionada", None))
        self.btn_cancelar_cita.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"peligro", None))
        self.lbl_prod_cap.setText(QCoreApplication.translate("MainWindow", u"Productos", None))
        self.lbl_prod_cap.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"subtitulo", None))
        self.btn_back_productos.setText(QCoreApplication.translate("MainWindow", u"\u2039", None))
        self.btn_back_productos.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"back", None))
        self.lbl_titulo_productos.setText(QCoreApplication.translate("MainWindow", u"Productos e insumos", None))
        self.lbl_titulo_productos.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"titulo", None))
        self.txt_buscar.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Buscar producto\u2026", None))
        self.btn_agregar.setText(QCoreApplication.translate("MainWindow", u"+ Agregar", None))
        self.btn_agregar.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"primary", None))
        self.btn_editar.setText(QCoreApplication.translate("MainWindow", u"Modificar", None))
        self.btn_editar.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"secundario", None))
        self.btn_eliminar.setText(QCoreApplication.translate("MainWindow", u"Eliminar", None))
        self.btn_eliminar.setProperty(u"variant", QCoreApplication.translate("MainWindow", u"peligro", None))
    # retranslateUi

