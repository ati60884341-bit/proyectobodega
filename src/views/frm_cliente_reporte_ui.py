# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'frm_cliente_reporte.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QCheckBox, QComboBox,
    QGroupBox, QHBoxLayout, QHeaderView, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QTableWidget,
    QTableWidgetItem, QVBoxLayout, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(980, 560)
        self.lay_principal = QVBoxLayout(Form)
        self.lay_principal.setObjectName(u"lay_principal")
        self.lbl_titulo = QLabel(Form)
        self.lbl_titulo.setObjectName(u"lbl_titulo")
        font = QFont()
        font.setPointSize(14)
        font.setBold(True)
        self.lbl_titulo.setFont(font)

        self.lay_principal.addWidget(self.lbl_titulo)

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

        self.txt_buscar = QLineEdit(self.grp_filtros)
        self.txt_buscar.setObjectName(u"txt_buscar")

        self.lay_filtros.addWidget(self.txt_buscar)

        self.btn_limpiar = QPushButton(self.grp_filtros)
        self.btn_limpiar.setObjectName(u"btn_limpiar")

        self.lay_filtros.addWidget(self.btn_limpiar)


        self.lay_principal.addWidget(self.grp_filtros)

        self.tbl_reporte = QTableWidget(Form)
        if (self.tbl_reporte.columnCount() < 7):
            self.tbl_reporte.setColumnCount(7)
        __qtablewidgetitem = QTableWidgetItem()
        self.tbl_reporte.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tbl_reporte.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tbl_reporte.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tbl_reporte.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tbl_reporte.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tbl_reporte.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.tbl_reporte.setHorizontalHeaderItem(6, __qtablewidgetitem6)
        self.tbl_reporte.setObjectName(u"tbl_reporte")
        self.tbl_reporte.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.tbl_reporte.setSelectionMode(QAbstractItemView.SingleSelection)
        self.tbl_reporte.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.tbl_reporte.setAlternatingRowColors(True)

        self.lay_principal.addWidget(self.tbl_reporte)

        self.lay_pie = QHBoxLayout()
        self.lay_pie.setObjectName(u"lay_pie")
        self.lbl_contador = QLabel(Form)
        self.lbl_contador.setObjectName(u"lbl_contador")

        self.lay_pie.addWidget(self.lbl_contador)

        self.btn_exportar = QPushButton(Form)
        self.btn_exportar.setObjectName(u"btn_exportar")
        self.btn_exportar.setMinimumSize(QSize(42, 36))
        self.btn_exportar.setMaximumSize(QSize(42, 36))
        self.btn_exportar.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.lay_pie.addWidget(self.btn_exportar)

        self.btn_imprimir = QPushButton(Form)
        self.btn_imprimir.setObjectName(u"btn_imprimir")
        self.btn_imprimir.setMinimumSize(QSize(42, 36))
        self.btn_imprimir.setMaximumSize(QSize(42, 36))
        self.btn_imprimir.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.lay_pie.addWidget(self.btn_imprimir)


        self.lay_principal.addLayout(self.lay_pie)

        self.lbl_detalle = QLabel(Form)
        self.lbl_detalle.setObjectName(u"lbl_detalle")
        font1 = QFont()
        font1.setBold(True)
        self.lbl_detalle.setFont(font1)

        self.lay_principal.addWidget(self.lbl_detalle)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Reporte de Clientes", None))
        self.lbl_titulo.setText(QCoreApplication.translate("Form", u"REPORTE DE CLIENTES", None))
        self.grp_filtros.setTitle(QCoreApplication.translate("Form", u"Filtros Multinivel", None))
        self.lbl_tipo_documento.setText(QCoreApplication.translate("Form", u"Documento:", None))
        self.cbo_tipo_documento.setItemText(0, QCoreApplication.translate("Form", u"TODOS", None))
        self.cbo_tipo_documento.setItemText(1, QCoreApplication.translate("Form", u"DNI", None))
        self.cbo_tipo_documento.setItemText(2, QCoreApplication.translate("Form", u"RUC", None))
        self.cbo_tipo_documento.setItemText(3, QCoreApplication.translate("Form", u"CE", None))

        self.chk_activos.setText(QCoreApplication.translate("Form", u"Solo activos", None))
        self.chk_con_deuda.setText(QCoreApplication.translate("Form", u"Solo con deuda", None))
        self.txt_buscar.setPlaceholderText(QCoreApplication.translate("Form", u"Buscar por documento o nombre...", None))
        self.btn_limpiar.setText(QCoreApplication.translate("Form", u"Limpiar", None))
        ___qtablewidgetitem = self.tbl_reporte.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"Tipo", None))
        ___qtablewidgetitem1 = self.tbl_reporte.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Documento", None))
        ___qtablewidgetitem2 = self.tbl_reporte.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Nombre completo", None))
        ___qtablewidgetitem3 = self.tbl_reporte.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"L\u00edmite S/", None))
        ___qtablewidgetitem4 = self.tbl_reporte.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("Form", u"Deuda S/", None))
        ___qtablewidgetitem5 = self.tbl_reporte.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("Form", u"Disponible S/", None))
        ___qtablewidgetitem6 = self.tbl_reporte.horizontalHeaderItem(6)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("Form", u"Estado", None))
        self.lbl_contador.setText("")
        self.btn_exportar.setText("")
        self.btn_imprimir.setText("")
        self.lbl_detalle.setText(QCoreApplication.translate("Form", u"Sin selecci\u00f3n activa.", None))
    # retranslateUi

