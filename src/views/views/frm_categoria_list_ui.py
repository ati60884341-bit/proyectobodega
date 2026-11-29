# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'frm_categoria_list.ui'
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
        Form.resize(640, 470)
        self.lbl_titulo = QLabel(Form)
        self.lbl_titulo.setObjectName(u"lbl_titulo")
        self.lbl_titulo.setGeometry(QRect(20, 10, 600, 28))
        font = QFont()
        font.setPointSize(13)
        font.setBold(True)
        self.lbl_titulo.setFont(font)
        self.txt_buscar = QLineEdit(Form)
        self.txt_buscar.setObjectName(u"txt_buscar")
        self.txt_buscar.setGeometry(QRect(20, 50, 470, 30))
        self.btn_buscar = QPushButton(Form)
        self.btn_buscar.setObjectName(u"btn_buscar")
        self.btn_buscar.setGeometry(QRect(500, 50, 120, 30))
        self.tbl_categorias = QTableWidget(Form)
        if (self.tbl_categorias.columnCount() < 2):
            self.tbl_categorias.setColumnCount(2)
        __qtablewidgetitem = QTableWidgetItem()
        self.tbl_categorias.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tbl_categorias.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        self.tbl_categorias.setObjectName(u"tbl_categorias")
        self.tbl_categorias.setGeometry(QRect(20, 90, 600, 320))
        self.tbl_categorias.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.tbl_categorias.setSelectionMode(QAbstractItemView.SingleSelection)
        self.tbl_categorias.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.tbl_categorias.setAlternatingRowColors(True)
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
        self.label_conteo.setGeometry(QRect(420, 426, 200, 24))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Categor\u00edas", None))
        self.lbl_titulo.setText(QCoreApplication.translate("Form", u"CAT\u00c1LOGO DE CATEGOR\u00cdAS", None))
        self.txt_buscar.setPlaceholderText(QCoreApplication.translate("Form", u"Buscar y presionar Enter...", None))
        self.btn_buscar.setText(QCoreApplication.translate("Form", u"Buscar", None))
        ___qtablewidgetitem = self.tbl_categorias.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"Categor\u00eda", None))
        ___qtablewidgetitem1 = self.tbl_categorias.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"N.\u00b0 productos", None))
        self.btn_nuevo.setText(QCoreApplication.translate("Form", u"Nuevo", None))
        self.btn_editar.setText(QCoreApplication.translate("Form", u"Editar", None))
        self.btn_eliminar.setText(QCoreApplication.translate("Form", u"Eliminar", None))
        self.label_conteo.setText("")
    # retranslateUi

