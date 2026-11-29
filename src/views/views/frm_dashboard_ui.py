# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'frm_dashboard.ui'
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
        self.lbl_categoria = QLabel(self.grp_filtros)
        self.lbl_categoria.setObjectName(u"lbl_categoria")

        self.lay_filtros.addWidget(self.lbl_categoria)

        self.cbo_categoria = QComboBox(self.grp_filtros)
        self.cbo_categoria.setObjectName(u"cbo_categoria")

        self.lay_filtros.addWidget(self.cbo_categoria)

        self.lbl_precio = QLabel(self.grp_filtros)
        self.lbl_precio.setObjectName(u"lbl_precio")

        self.lay_filtros.addWidget(self.lbl_precio)

        self.cbo_rango_precio = QComboBox(self.grp_filtros)
        self.cbo_rango_precio.addItem("")
        self.cbo_rango_precio.addItem("")
        self.cbo_rango_precio.addItem("")
        self.cbo_rango_precio.addItem("")
        self.cbo_rango_precio.setObjectName(u"cbo_rango_precio")

        self.lay_filtros.addWidget(self.cbo_rango_precio)

        self.chk_stock_bajo = QCheckBox(self.grp_filtros)
        self.chk_stock_bajo.setObjectName(u"chk_stock_bajo")

        self.lay_filtros.addWidget(self.chk_stock_bajo)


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

        self.frame_kpi_normal = QFrame(Form)
        self.frame_kpi_normal.setObjectName(u"frame_kpi_normal")
        self.frame_kpi_normal.setFrameShape(QFrame.StyledPanel)
        self.lay_kpi_normal = QVBoxLayout(self.frame_kpi_normal)
        self.lay_kpi_normal.setObjectName(u"lay_kpi_normal")
        self.lbl_tit_normal = QLabel(self.frame_kpi_normal)
        self.lbl_tit_normal.setObjectName(u"lbl_tit_normal")
        self.lbl_tit_normal.setAlignment(Qt.AlignCenter)

        self.lay_kpi_normal.addWidget(self.lbl_tit_normal)

        self.lbl_kpi_normal = QLabel(self.frame_kpi_normal)
        self.lbl_kpi_normal.setObjectName(u"lbl_kpi_normal")
        self.lbl_kpi_normal.setFont(font1)
        self.lbl_kpi_normal.setAlignment(Qt.AlignCenter)

        self.lay_kpi_normal.addWidget(self.lbl_kpi_normal)


        self.lay_kpis.addWidget(self.frame_kpi_normal)

        self.frame_kpi_bajo = QFrame(Form)
        self.frame_kpi_bajo.setObjectName(u"frame_kpi_bajo")
        self.frame_kpi_bajo.setFrameShape(QFrame.StyledPanel)
        self.lay_kpi_bajo = QVBoxLayout(self.frame_kpi_bajo)
        self.lay_kpi_bajo.setObjectName(u"lay_kpi_bajo")
        self.lbl_tit_bajo = QLabel(self.frame_kpi_bajo)
        self.lbl_tit_bajo.setObjectName(u"lbl_tit_bajo")
        self.lbl_tit_bajo.setAlignment(Qt.AlignCenter)

        self.lay_kpi_bajo.addWidget(self.lbl_tit_bajo)

        self.lbl_kpi_bajo = QLabel(self.frame_kpi_bajo)
        self.lbl_kpi_bajo.setObjectName(u"lbl_kpi_bajo")
        self.lbl_kpi_bajo.setFont(font1)
        self.lbl_kpi_bajo.setAlignment(Qt.AlignCenter)

        self.lay_kpi_bajo.addWidget(self.lbl_kpi_bajo)


        self.lay_kpis.addWidget(self.frame_kpi_bajo)

        self.frame_kpi_valor = QFrame(Form)
        self.frame_kpi_valor.setObjectName(u"frame_kpi_valor")
        self.frame_kpi_valor.setFrameShape(QFrame.StyledPanel)
        self.lay_kpi_valor = QVBoxLayout(self.frame_kpi_valor)
        self.lay_kpi_valor.setObjectName(u"lay_kpi_valor")
        self.lbl_tit_valor = QLabel(self.frame_kpi_valor)
        self.lbl_tit_valor.setObjectName(u"lbl_tit_valor")
        self.lbl_tit_valor.setAlignment(Qt.AlignCenter)

        self.lay_kpi_valor.addWidget(self.lbl_tit_valor)

        self.lbl_kpi_valor = QLabel(self.frame_kpi_valor)
        self.lbl_kpi_valor.setObjectName(u"lbl_kpi_valor")
        self.lbl_kpi_valor.setFont(font1)
        self.lbl_kpi_valor.setAlignment(Qt.AlignCenter)

        self.lay_kpi_valor.addWidget(self.lbl_kpi_valor)


        self.lay_kpis.addWidget(self.frame_kpi_valor)


        self.lay_principal.addLayout(self.lay_kpis)

        self.lay_graficos = QHBoxLayout()
        self.lay_graficos.setObjectName(u"lay_graficos")
        self.frame_grafico_estado = QGroupBox(Form)
        self.frame_grafico_estado.setObjectName(u"frame_grafico_estado")
        self.frame_grafico_estado.setMinimumSize(QSize(0, 260))

        self.lay_graficos.addWidget(self.frame_grafico_estado)

        self.frame_grafico_categorias = QGroupBox(Form)
        self.frame_grafico_categorias.setObjectName(u"frame_grafico_categorias")
        self.frame_grafico_categorias.setMinimumSize(QSize(0, 260))

        self.lay_graficos.addWidget(self.frame_grafico_categorias)


        self.lay_principal.addLayout(self.lay_graficos)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Tablero Gerencial de Inventario", None))
        self.lbl_titulo.setText(QCoreApplication.translate("Form", u"Tablero Gerencial y Estad\u00edsticas de Inventario", None))
        self.btn_nuevo_tx.setText(QCoreApplication.translate("Form", u"+ Registrar Producto (TX)", None))
        self.grp_filtros.setTitle(QCoreApplication.translate("Form", u"Filtros Din\u00e1micos de Segmentaci\u00f3n", None))
        self.lbl_categoria.setText(QCoreApplication.translate("Form", u"Categor\u00eda:", None))
        self.lbl_precio.setText(QCoreApplication.translate("Form", u"Precio:", None))
        self.cbo_rango_precio.setItemText(0, QCoreApplication.translate("Form", u"TODOS", None))
        self.cbo_rango_precio.setItemText(1, QCoreApplication.translate("Form", u"Hasta S/ 5", None))
        self.cbo_rango_precio.setItemText(2, QCoreApplication.translate("Form", u"S/ 5 a S/ 10", None))
        self.cbo_rango_precio.setItemText(3, QCoreApplication.translate("Form", u"M\u00e1s de S/ 10", None))

        self.chk_stock_bajo.setText(QCoreApplication.translate("Form", u"Mostrar solo productos con stock bajo", None))
        self.lbl_tit_total.setText(QCoreApplication.translate("Form", u"TOTAL PRODUCTOS", None))
        self.lbl_kpi_total.setText(QCoreApplication.translate("Form", u"0", None))
        self.lbl_tit_normal.setText(QCoreApplication.translate("Form", u"STOCK NORMAL", None))
        self.lbl_kpi_normal.setText(QCoreApplication.translate("Form", u"0", None))
        self.lbl_tit_bajo.setText(QCoreApplication.translate("Form", u"STOCK BAJO", None))
        self.lbl_kpi_bajo.setText(QCoreApplication.translate("Form", u"0", None))
        self.lbl_tit_valor.setText(QCoreApplication.translate("Form", u"VALOR DEL INVENTARIO (S/)", None))
        self.lbl_kpi_valor.setText(QCoreApplication.translate("Form", u"0", None))
        self.frame_grafico_estado.setTitle(QCoreApplication.translate("Form", u"Estado del Stock (%)", None))
        self.frame_grafico_categorias.setTitle(QCoreApplication.translate("Form", u"Productos por Categor\u00eda", None))
    # retranslateUi

