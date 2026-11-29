# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'frm_cliente_list.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QHeaderView, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QTableWidget,
    QTableWidgetItem, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(900, 470)
        self.lbl_titulo = QLabel(Form)
        self.lbl_titulo.setObjectName(u"lbl_titulo")
        self.lbl_titulo.setGeometry(QRect(20, 10, 860, 28))
        font = QFont()
        font.setPointSize(13)
        font.setBold(True)
        self.lbl_titulo.setFont(font)
        self.txt_buscar = QLineEdit(Form)
        self.txt_buscar.setObjectName(u"txt_buscar")
        self.txt_buscar.setGeometry(QRect(20, 50, 730, 30))
        self.btn_buscar = QPushButton(Form)
        self.btn_buscar.setObjectName(u"btn_buscar")
        self.btn_buscar.setGeometry(QRect(760, 50, 120, 30))
        self.tbl_clientes = QTableWidget(Form)
        if (self.tbl_clientes.columnCount() < 7):
            self.tbl_clientes.setColumnCount(7)
        __qtablewidgetitem = QTableWidgetItem()
        self.tbl_clientes.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tbl_clientes.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tbl_clientes.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tbl_clientes.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tbl_clientes.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tbl_clientes.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.tbl_clientes.setHorizontalHeaderItem(6, __qtablewidgetitem6)
        self.tbl_clientes.setObjectName(u"tbl_clientes")
        self.tbl_clientes.setGeometry(QRect(20, 90, 860, 320))
        self.tbl_clientes.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.tbl_clientes.setSelectionMode(QAbstractItemView.SingleSelection)
        self.tbl_clientes.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.tbl_clientes.setAlternatingRowColors(True)
        self.btn_nuevo = QPushButton(Form)
        self.btn_nuevo.setObjectName(u"btn_nuevo")
        self.btn_nuevo.setGeometry(QRect(20, 420, 120, 34))
        self.btn_editar = QPushButton(Form)
        self.btn_editar.setObjectName(u"btn_editar")
        self.btn_editar.setGeometry(QRect(150, 420, 120, 34))
        self.btn_eliminar = QPushButton(Form)
        self.btn_eliminar.setObjectName(u"btn_eliminar")
        self.btn_eliminar.setGeometry(QRect(280, 420, 120, 34))
        self.label_conteo = QLabel(Form)
        self.label_conteo.setObjectName(u"label_conteo")
        self.label_conteo.setGeometry(QRect(420, 426, 460, 24))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Clientes", None))
        self.lbl_titulo.setText(QCoreApplication.translate("Form", u"CAT\u00c1LOGO DE CLIENTES", None))
        self.txt_buscar.setPlaceholderText(QCoreApplication.translate("Form", u"Buscar y presionar Enter...", None))
        self.btn_buscar.setText(QCoreApplication.translate("Form", u"Buscar", None))
        ___qtablewidgetitem = self.tbl_clientes.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"Tipo", None))
        ___qtablewidgetitem1 = self.tbl_clientes.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Documento", None))
        ___qtablewidgetitem2 = self.tbl_clientes.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Nombre completo", None))
        ___qtablewidgetitem3 = self.tbl_clientes.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"Tel\u00e9fono", None))
        ___qtablewidgetitem4 = self.tbl_clientes.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("Form", u"L\u00edmite S/", None))
        ___qtablewidgetitem5 = self.tbl_clientes.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("Form", u"Deuda S/", None))
        ___qtablewidgetitem6 = self.tbl_clientes.horizontalHeaderItem(6)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("Form", u"Estado", None))
        self.btn_nuevo.setText(QCoreApplication.translate("Form", u"Nuevo", None))
        self.btn_editar.setText(QCoreApplication.translate("Form", u"Editar", None))
        self.btn_eliminar.setText(QCoreApplication.translate("Form", u"Eliminar", None))
        self.label_conteo.setText("")
    # retranslateUi

