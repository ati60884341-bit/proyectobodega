# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'frm_producto_form.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDialog, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QWidget)

class Ui_ProductoFormDialog(object):
    def setupUi(self, ProductoFormDialog):
        if not ProductoFormDialog.objectName():
            ProductoFormDialog.setObjectName(u"ProductoFormDialog")
        ProductoFormDialog.resize(460, 492)
        self.lbl_titulo = QLabel(ProductoFormDialog)
        self.lbl_titulo.setObjectName(u"lbl_titulo")
        self.lbl_titulo.setGeometry(QRect(20, 10, 420, 28))
        font = QFont()
        font.setPointSize(13)
        font.setBold(True)
        self.lbl_titulo.setFont(font)
        self.lbl_codigo_barras = QLabel(ProductoFormDialog)
        self.lbl_codigo_barras.setObjectName(u"lbl_codigo_barras")
        self.lbl_codigo_barras.setGeometry(QRect(20, 50, 420, 20))
        self.txt_codigo_barras = QLineEdit(ProductoFormDialog)
        self.txt_codigo_barras.setObjectName(u"txt_codigo_barras")
        self.txt_codigo_barras.setGeometry(QRect(20, 72, 420, 30))
        self.lbl_nombre_producto = QLabel(ProductoFormDialog)
        self.lbl_nombre_producto.setObjectName(u"lbl_nombre_producto")
        self.lbl_nombre_producto.setGeometry(QRect(20, 112, 420, 20))
        self.txt_nombre_producto = QLineEdit(ProductoFormDialog)
        self.txt_nombre_producto.setObjectName(u"txt_nombre_producto")
        self.txt_nombre_producto.setGeometry(QRect(20, 134, 420, 30))
        self.lbl_precio_producto = QLabel(ProductoFormDialog)
        self.lbl_precio_producto.setObjectName(u"lbl_precio_producto")
        self.lbl_precio_producto.setGeometry(QRect(20, 174, 420, 20))
        self.txt_precio_producto = QLineEdit(ProductoFormDialog)
        self.txt_precio_producto.setObjectName(u"txt_precio_producto")
        self.txt_precio_producto.setGeometry(QRect(20, 196, 420, 30))
        self.lbl_stock_actual = QLabel(ProductoFormDialog)
        self.lbl_stock_actual.setObjectName(u"lbl_stock_actual")
        self.lbl_stock_actual.setGeometry(QRect(20, 236, 420, 20))
        self.txt_stock_actual = QLineEdit(ProductoFormDialog)
        self.txt_stock_actual.setObjectName(u"txt_stock_actual")
        self.txt_stock_actual.setGeometry(QRect(20, 258, 420, 30))
        self.lbl_stock_minimo = QLabel(ProductoFormDialog)
        self.lbl_stock_minimo.setObjectName(u"lbl_stock_minimo")
        self.lbl_stock_minimo.setGeometry(QRect(20, 298, 420, 20))
        self.txt_stock_minimo = QLineEdit(ProductoFormDialog)
        self.txt_stock_minimo.setObjectName(u"txt_stock_minimo")
        self.txt_stock_minimo.setGeometry(QRect(20, 320, 420, 30))
        self.lbl_categoria_id = QLabel(ProductoFormDialog)
        self.lbl_categoria_id.setObjectName(u"lbl_categoria_id")
        self.lbl_categoria_id.setGeometry(QRect(20, 360, 420, 20))
        self.cbo_categoria_id = QComboBox(ProductoFormDialog)
        self.cbo_categoria_id.setObjectName(u"cbo_categoria_id")
        self.cbo_categoria_id.setGeometry(QRect(20, 382, 420, 30))
        self.btn_guardar = QPushButton(ProductoFormDialog)
        self.btn_guardar.setObjectName(u"btn_guardar")
        self.btn_guardar.setGeometry(QRect(20, 436, 200, 36))
        self.btn_cancelar = QPushButton(ProductoFormDialog)
        self.btn_cancelar.setObjectName(u"btn_cancelar")
        self.btn_cancelar.setGeometry(QRect(240, 436, 200, 36))

        self.retranslateUi(ProductoFormDialog)

        QMetaObject.connectSlotsByName(ProductoFormDialog)
    # setupUi

    def retranslateUi(self, ProductoFormDialog):
        ProductoFormDialog.setWindowTitle(QCoreApplication.translate("ProductoFormDialog", u"Registro de producto", None))
        self.lbl_titulo.setText(QCoreApplication.translate("ProductoFormDialog", u"REGISTRO DE PRODUCTO", None))
        self.lbl_codigo_barras.setText(QCoreApplication.translate("ProductoFormDialog", u"C\u00f3digo de barras (opcional):", None))
        self.lbl_nombre_producto.setText(QCoreApplication.translate("ProductoFormDialog", u"Nombre del producto:", None))
        self.lbl_precio_producto.setText(QCoreApplication.translate("ProductoFormDialog", u"Precio de venta (S/):", None))
        self.lbl_stock_actual.setText(QCoreApplication.translate("ProductoFormDialog", u"Stock actual:", None))
        self.lbl_stock_minimo.setText(QCoreApplication.translate("ProductoFormDialog", u"Stock m\u00ednimo:", None))
        self.lbl_categoria_id.setText(QCoreApplication.translate("ProductoFormDialog", u"Categor\u00eda:", None))
        self.btn_guardar.setText(QCoreApplication.translate("ProductoFormDialog", u"Guardar", None))
        self.btn_cancelar.setText(QCoreApplication.translate("ProductoFormDialog", u"Cancelar", None))
    # retranslateUi

