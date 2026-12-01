# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'frm_dashboard_cliente.ui'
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QFrame,
    QGroupBox, QHBoxLayout, QLabel, QPushButton,
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(960, 580)
        self.lay_principal = QVBoxLayout(Form)
        self.lay_principal.setObjectName(u"lay_principal")
        self.lay_cabecera = QHBoxLayout()
        self.lay_cabecera.setObjectName(u"lay_cabecera")
        self.lbl_titulo = QLabel(Form)
        self.lbl_titulo.setObjectName(u"lbl_titulo")
        font = QFont()
        font.setPointSize(14)
        font.setBold(True)
        self.lbl_titulo.setFont(font)

        self.lay_cabecera.addWidget(self.lbl_titulo)

        self.spacer_cabecera = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.lay_cabecera.addItem(self.spacer_cabecera)

        self.btn_nuevo_tx = QPushButton(Form)
        self.btn_nuevo_tx.setObjectName(u"btn_nuevo_tx")

        self.lay_cabecera.addWidget(self.btn_nuevo_tx)


        self.lay_principal.addLayout(self.lay_cabecera)

        self.grp_filtros = QGroupBox(Form)
        self.grp_filtros.setObjectName(u"grp_filtros")
        self.lay_filtros = QHBoxLayout(self.grp_filtros)
        self.lay_filtros.setObjectName(u"lay_filtros")
        self.lbl_tipo_documento = QLabel(self.grp_filtros)
        self.lbl_tipo_documento.setObjectName(u"lbl_tipo_documento")

        self.lay_filtros.addWidget(self.lbl_tipo_documento)

        self.cbo_tipo_documento = QComboBox(self.grp_filtros)
        self.cbo_tipo_documento.addItem("")
        self.cbo_tipo_documento.addItem("")
        self.cbo_tipo_documento.addItem("")
        self.cbo_tipo_documento.addItem("")
        self.cbo_tipo_documento.setObjectName(u"cbo_tipo_documento")

        self.lay_filtros.addWidget(self.cbo_tipo_documento)

        self.chk_activos = QCheckBox(self.grp_filtros)
        self.chk_activos.setObjectName(u"chk_activos")

        self.lay_filtros.addWidget(self.chk_activos)

        self.chk_con_deuda = QCheckBox(self.grp_filtros)
        self.chk_con_deuda.setObjectName(u"chk_con_deuda")

        self.lay_filtros.addWidget(self.chk_con_deuda)


        self.lay_principal.addWidget(self.grp_filtros)

        self.lay_kpis = QHBoxLayout()
        self.lay_kpis.setObjectName(u"lay_kpis")
        self.frame_kpi_total = QFrame(Form)
        self.frame_kpi_total.setObjectName(u"frame_kpi_total")
        self.frame_kpi_total.setFrameShape(QFrame.StyledPanel)
        self.lay_kpi_total = QVBoxLayout(self.frame_kpi_total)
        self.lay_kpi_total.setObjectName(u"lay_kpi_total")
        self.lbl_tit_total = QLabel(self.frame_kpi_total)
        self.lbl_tit_total.setObjectName(u"lbl_tit_total")
        self.lbl_tit_total.setAlignment(Qt.AlignCenter)

        self.lay_kpi_total.addWidget(self.lbl_tit_total)

        self.lbl_kpi_total = QLabel(self.frame_kpi_total)
        self.lbl_kpi_total.setObjectName(u"lbl_kpi_total")
        font1 = QFont()
        font1.setPointSize(22)
        font1.setBold(True)
        self.lbl_kpi_total.setFont(font1)
        self.lbl_kpi_total.setAlignment(Qt.AlignCenter)

        self.lay_kpi_total.addWidget(self.lbl_kpi_total)


        self.lay_kpis.addWidget(self.frame_kpi_total)

        self.frame_kpi_activos = QFrame(Form)
        self.frame_kpi_activos.setObjectName(u"frame_kpi_activos")
        self.frame_kpi_activos.setFrameShape(QFrame.StyledPanel)
        self.lay_kpi_activos = QVBoxLayout(self.frame_kpi_activos)
        self.lay_kpi_activos.setObjectName(u"lay_kpi_activos")
        self.lbl_tit_activos = QLabel(self.frame_kpi_activos)
        self.lbl_tit_activos.setObjectName(u"lbl_tit_activos")
        self.lbl_tit_activos.setAlignment(Qt.AlignCenter)

        self.lay_kpi_activos.addWidget(self.lbl_tit_activos)

        self.lbl_kpi_activos = QLabel(self.frame_kpi_activos)
        self.lbl_kpi_activos.setObjectName(u"lbl_kpi_activos")
        self.lbl_kpi_activos.setFont(font1)
        self.lbl_kpi_activos.setAlignment(Qt.AlignCenter)

        self.lay_kpi_activos.addWidget(self.lbl_kpi_activos)


        self.lay_kpis.addWidget(self.frame_kpi_activos)

        self.frame_kpi_inactivos = QFrame(Form)
        self.frame_kpi_inactivos.setObjectName(u"frame_kpi_inactivos")
        self.frame_kpi_inactivos.setFrameShape(QFrame.StyledPanel)
        self.lay_kpi_inactivos = QVBoxLayout(self.frame_kpi_inactivos)
        self.lay_kpi_inactivos.setObjectName(u"lay_kpi_inactivos")
        self.lbl_tit_inactivos = QLabel(self.frame_kpi_inactivos)
        self.lbl_tit_inactivos.setObjectName(u"lbl_tit_inactivos")
        self.lbl_tit_inactivos.setAlignment(Qt.AlignCenter)

        self.lay_kpi_inactivos.addWidget(self.lbl_tit_inactivos)

        self.lbl_kpi_inactivos = QLabel(self.frame_kpi_inactivos)
        self.lbl_kpi_inactivos.setObjectName(u"lbl_kpi_inactivos")
        self.lbl_kpi_inactivos.setFont(font1)
        self.lbl_kpi_inactivos.setAlignment(Qt.AlignCenter)

        self.lay_kpi_inactivos.addWidget(self.lbl_kpi_inactivos)


        self.lay_kpis.addWidget(self.frame_kpi_inactivos)

        self.frame_kpi_deuda = QFrame(Form)
        self.frame_kpi_deuda.setObjectName(u"frame_kpi_deuda")
        self.frame_kpi_deuda.setFrameShape(QFrame.StyledPanel)
        self.lay_kpi_deuda = QVBoxLayout(self.frame_kpi_deuda)
        self.lay_kpi_deuda.setObjectName(u"lay_kpi_deuda")
        self.lbl_tit_deuda = QLabel(self.frame_kpi_deuda)
        self.lbl_tit_deuda.setObjectName(u"lbl_tit_deuda")
        self.lbl_tit_deuda.setAlignment(Qt.AlignCenter)

        self.lay_kpi_deuda.addWidget(self.lbl_tit_deuda)

        self.lbl_kpi_deuda = QLabel(self.frame_kpi_deuda)
        self.lbl_kpi_deuda.setObjectName(u"lbl_kpi_deuda")
        self.lbl_kpi_deuda.setFont(font1)
        self.lbl_kpi_deuda.setAlignment(Qt.AlignCenter)

        self.lay_kpi_deuda.addWidget(self.lbl_kpi_deuda)


        self.lay_kpis.addWidget(self.frame_kpi_deuda)


        self.lay_principal.addLayout(self.lay_kpis)

        self.lay_graficos = QHBoxLayout()
        self.lay_graficos.setObjectName(u"lay_graficos")
        self.frame_grafico_estado = QGroupBox(Form)
        self.frame_grafico_estado.setObjectName(u"frame_grafico_estado")
        self.frame_grafico_estado.setMinimumSize(QSize(0, 260))

        self.lay_graficos.addWidget(self.frame_grafico_estado)

        self.frame_grafico_barras = QGroupBox(Form)
        self.frame_grafico_barras.setObjectName(u"frame_grafico_barras")
        self.frame_grafico_barras.setMinimumSize(QSize(0, 260))

        self.lay_graficos.addWidget(self.frame_grafico_barras)


        self.lay_principal.addLayout(self.lay_graficos)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Tablero Gerencial de Clientes", None))
        self.lbl_titulo.setText(QCoreApplication.translate("Form", u"Tablero Gerencial de Clientes y Estad\u00edsticas", None))
        self.btn_nuevo_tx.setText(QCoreApplication.translate("Form", u"+ Registrar Cliente (TX)", None))
        self.grp_filtros.setTitle(QCoreApplication.translate("Form", u"Filtros Din\u00e1micos de Segmentaci\u00f3n", None))
        self.lbl_tipo_documento.setText(QCoreApplication.translate("Form", u"Documento:", None))
        self.cbo_tipo_documento.setItemText(0, QCoreApplication.translate("Form", u"TODOS", None))
        self.cbo_tipo_documento.setItemText(1, QCoreApplication.translate("Form", u"DNI", None))
        self.cbo_tipo_documento.setItemText(2, QCoreApplication.translate("Form", u"RUC", None))
        self.cbo_tipo_documento.setItemText(3, QCoreApplication.translate("Form", u"CE", None))

        self.chk_activos.setText(QCoreApplication.translate("Form", u"Mostrar solo clientes activos", None))
        self.chk_con_deuda.setText(QCoreApplication.translate("Form", u"Mostrar solo clientes con deuda", None))
        self.lbl_tit_total.setText(QCoreApplication.translate("Form", u"TOTAL CLIENTES", None))
        self.lbl_kpi_total.setText(QCoreApplication.translate("Form", u"0", None))
        self.lbl_tit_activos.setText(QCoreApplication.translate("Form", u"ACTIVOS", None))
        self.lbl_kpi_activos.setText(QCoreApplication.translate("Form", u"0", None))
        self.lbl_tit_inactivos.setText(QCoreApplication.translate("Form", u"INACTIVOS", None))
        self.lbl_kpi_inactivos.setText(QCoreApplication.translate("Form", u"0", None))
        self.lbl_tit_deuda.setText(QCoreApplication.translate("Form", u"DEUDA TOTAL (S/)", None))
        self.lbl_kpi_deuda.setText(QCoreApplication.translate("Form", u"0", None))
        self.frame_grafico_estado.setTitle(QCoreApplication.translate("Form", u"Clientes Activos (%)", None))
        self.frame_grafico_barras.setTitle(QCoreApplication.translate("Form", u"Clientes por Tipo de Documento", None))
    # retranslateUi

