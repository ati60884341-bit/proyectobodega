# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'frm_proveedor_form.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QWidget)

class Ui_ProveedorFormDialog(object):
    def setupUi(self, ProveedorFormDialog):
        if not ProveedorFormDialog.objectName():
            ProveedorFormDialog.setObjectName(u"ProveedorFormDialog")
        ProveedorFormDialog.resize(460, 306)
        self.lbl_titulo = QLabel(ProveedorFormDialog)
        self.lbl_titulo.setObjectName(u"lbl_titulo")
        self.lbl_titulo.setGeometry(QRect(20, 10, 420, 28))
        font = QFont()
        font.setPointSize(13)
        font.setBold(True)
        self.lbl_titulo.setFont(font)
        self.lbl_ruc = QLabel(ProveedorFormDialog)
        self.lbl_ruc.setObjectName(u"lbl_ruc")
        self.lbl_ruc.setGeometry(QRect(20, 50, 420, 20))
        self.txt_ruc = QLineEdit(ProveedorFormDialog)
        self.txt_ruc.setObjectName(u"txt_ruc")
        self.txt_ruc.setGeometry(QRect(20, 72, 420, 30))
        self.lbl_razon_social = QLabel(ProveedorFormDialog)
        self.lbl_razon_social.setObjectName(u"lbl_razon_social")
        self.lbl_razon_social.setGeometry(QRect(20, 112, 420, 20))
        self.txt_razon_social = QLineEdit(ProveedorFormDialog)
        self.txt_razon_social.setObjectName(u"txt_razon_social")
        self.txt_razon_social.setGeometry(QRect(20, 134, 420, 30))
        self.lbl_telefono = QLabel(ProveedorFormDialog)
        self.lbl_telefono.setObjectName(u"lbl_telefono")
        self.lbl_telefono.setGeometry(QRect(20, 174, 420, 20))
        self.txt_telefono = QLineEdit(ProveedorFormDialog)
        self.txt_telefono.setObjectName(u"txt_telefono")
        self.txt_telefono.setGeometry(QRect(20, 196, 420, 30))
        self.btn_guardar = QPushButton(ProveedorFormDialog)
        self.btn_guardar.setObjectName(u"btn_guardar")
        self.btn_guardar.setGeometry(QRect(20, 250, 200, 36))
        self.btn_cancelar = QPushButton(ProveedorFormDialog)
        self.btn_cancelar.setObjectName(u"btn_cancelar")
        self.btn_cancelar.setGeometry(QRect(240, 250, 200, 36))

        self.retranslateUi(ProveedorFormDialog)

        QMetaObject.connectSlotsByName(ProveedorFormDialog)
    # setupUi

    def retranslateUi(self, ProveedorFormDialog):
        ProveedorFormDialog.setWindowTitle(QCoreApplication.translate("ProveedorFormDialog", u"Registro de proveedor", None))
        self.lbl_titulo.setText(QCoreApplication.translate("ProveedorFormDialog", u"REGISTRO DE PROVEEDOR", None))
        self.lbl_ruc.setText(QCoreApplication.translate("ProveedorFormDialog", u"RUC:", None))
        self.lbl_razon_social.setText(QCoreApplication.translate("ProveedorFormDialog", u"Raz\u00f3n social:", None))
        self.lbl_telefono.setText(QCoreApplication.translate("ProveedorFormDialog", u"Tel\u00e9fono (opcional):", None))
        self.btn_guardar.setText(QCoreApplication.translate("ProveedorFormDialog", u"Guardar", None))
        self.btn_cancelar.setText(QCoreApplication.translate("ProveedorFormDialog", u"Cancelar", None))
    # retranslateUi

