# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'frm_dashboard_proveedor.ui'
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
        self.lbl_tipo = QLabel(self.grp_filtros)
        self.lbl_tipo.setObjectName(u"lbl_tipo")

        self.lay_filtros.addWidget(self.lbl_tipo)

        self.cbo_tipo = QComboBox(self.grp_filtros)
        self.cbo_tipo.addItem("")
        self.cbo_tipo.addItem("")
        self.cbo_tipo.addItem("")
        self.cbo_tipo.setObjectName(u"cbo_tipo")

        self.lay_filtros.addWidget(self.cbo_tipo)

        self.lbl_telefono = QLabel(self.grp_filtros)
        self.lbl_telefono.setObjectName(u"lbl_telefono")

        self.lay_filtros.addWidget(self.lbl_telefono)

        self.cbo_telefono = QComboBox(self.grp_filtros)
        self.cbo_telefono.addItem("")
        self.cbo_telefono.addItem("")
        self.cbo_telefono.addItem("")
        self.cbo_telefono.setObjectName(u"cbo_telefono")

        self.lay_filtros.addWidget(self.cbo_telefono)

        self.chk_con_compras = QCheckBox(self.grp_filtros)
        self.chk_con_compras.setObjectName(u"chk_con_compras")

        self.lay_filtros.addWidget(self.chk_con_compras)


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

        self.frame_kpi_con_compras = QFrame(Form)
        self.frame_kpi_con_compras.setObjectName(u"frame_kpi_con_compras")
        self.frame_kpi_con_compras.setFrameShape(QFrame.StyledPanel)
        self.lay_kpi_con_compras = QVBoxLayout(self.frame_kpi_con_compras)
        self.lay_kpi_con_compras.setObjectName(u"lay_kpi_con_compras")
        self.lbl_tit_con_compras = QLabel(self.frame_kpi_con_compras)
        self.lbl_tit_con_compras.setObjectName(u"lbl_tit_con_compras")
        self.lbl_tit_con_compras.setAlignment(Qt.AlignCenter)

        self.lay_kpi_con_compras.addWidget(self.lbl_tit_con_compras)

        self.lbl_kpi_con_compras = QLabel(self.frame_kpi_con_compras)
        self.lbl_kpi_con_compras.setObjectName(u"lbl_kpi_con_compras")
        self.lbl_kpi_con_compras.setFont(font1)
        self.lbl_kpi_con_compras.setAlignment(Qt.AlignCenter)

        self.lay_kpi_con_compras.addWidget(self.lbl_kpi_con_compras)


        self.lay_kpis.addWidget(self.frame_kpi_con_compras)

        self.frame_kpi_sin_compras = QFrame(Form)
        self.frame_kpi_sin_compras.setObjectName(u"frame_kpi_sin_compras")
        self.frame_kpi_sin_compras.setFrameShape(QFrame.StyledPanel)
        self.lay_kpi_sin_compras = QVBoxLayout(self.frame_kpi_sin_compras)
        self.lay_kpi_sin_compras.setObjectName(u"lay_kpi_sin_compras")
        self.lbl_tit_sin_compras = QLabel(self.frame_kpi_sin_compras)
        self.lbl_tit_sin_compras.setObjectName(u"lbl_tit_sin_compras")
        self.lbl_tit_sin_compras.setAlignment(Qt.AlignCenter)

        self.lay_kpi_sin_compras.addWidget(self.lbl_tit_sin_compras)

        self.lbl_kpi_sin_compras = QLabel(self.frame_kpi_sin_compras)
        self.lbl_kpi_sin_compras.setObjectName(u"lbl_kpi_sin_compras")
        self.lbl_kpi_sin_compras.setFont(font1)
        self.lbl_kpi_sin_compras.setAlignment(Qt.AlignCenter)

        self.lay_kpi_sin_compras.addWidget(self.lbl_kpi_sin_compras)


        self.lay_kpis.addWidget(self.frame_kpi_sin_compras)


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
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Tablero Gerencial de Proveedores", None))
        self.lbl_titulo.setText(QCoreApplication.translate("Form", u"Tablero Gerencial de Proveedores y Estad\u00edsticas", None))
        self.btn_nuevo_tx.setText(QCoreApplication.translate("Form", u"+ Registrar Proveedor (TX)", None))
        self.grp_filtros.setTitle(QCoreApplication.translate("Form", u"Filtros Din\u00e1micos de Segmentaci\u00f3n", None))
        self.lbl_tipo.setText(QCoreApplication.translate("Form", u"Tipo:", None))
        self.cbo_tipo.setItemText(0, QCoreApplication.translate("Form", u"TODOS", None))
        self.cbo_tipo.setItemText(1, QCoreApplication.translate("Form", u"EMPRESA", None))
        self.cbo_tipo.setItemText(2, QCoreApplication.translate("Form", u"PERSONA NATURAL", None))

        self.lbl_telefono.setText(QCoreApplication.translate("Form", u"Tel\u00e9fono:", None))
        self.cbo_telefono.setItemText(0, QCoreApplication.translate("Form", u"TODOS", None))
        self.cbo_telefono.setItemText(1, QCoreApplication.translate("Form", u"CON TEL\u00c9FONO", None))
        self.cbo_telefono.setItemText(2, QCoreApplication.translate("Form", u"SIN TEL\u00c9FONO", None))

        self.chk_con_compras.setText(QCoreApplication.translate("Form", u"Mostrar solo proveedores con compras", None))
        self.lbl_tit_total.setText(QCoreApplication.translate("Form", u"TOTAL PROVEEDORES", None))
        self.lbl_kpi_total.setText(QCoreApplication.translate("Form", u"0", None))
        self.lbl_tit_con_compras.setText(QCoreApplication.translate("Form", u"CON COMPRAS", None))
        self.lbl_kpi_con_compras.setText(QCoreApplication.translate("Form", u"0", None))
        self.lbl_tit_sin_compras.setText(QCoreApplication.translate("Form", u"SIN COMPRAS", None))
        self.lbl_kpi_sin_compras.setText(QCoreApplication.translate("Form", u"0", None))
        self.frame_grafico_estado.setTitle(QCoreApplication.translate("Form", u"Proveedores con Compras (%)", None))
        self.frame_grafico_barras.setTitle(QCoreApplication.translate("Form", u"Proveedores por Tipo", None))
    # retranslateUi

