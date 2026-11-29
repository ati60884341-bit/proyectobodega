# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'frm_login.ui'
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

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(560, 250)
        self.lbl_titulo = QLabel(Form)
        self.lbl_titulo.setObjectName(u"lbl_titulo")
        self.lbl_titulo.setGeometry(QRect(20, 16, 520, 34))
        font = QFont()
        font.setPointSize(14)
        font.setBold(True)
        self.lbl_titulo.setFont(font)
        self.lbl_titulo.setAlignment(Qt.AlignCenter)
        self.lbl_usuario = QLabel(Form)
        self.lbl_usuario.setObjectName(u"lbl_usuario")
        self.lbl_usuario.setGeometry(QRect(60, 72, 140, 30))
        self.txt_usuario = QLineEdit(Form)
        self.txt_usuario.setObjectName(u"txt_usuario")
        self.txt_usuario.setGeometry(QRect(200, 72, 300, 30))
        self.txt_usuario.setMaxLength(8)
        self.lbl_password = QLabel(Form)
        self.lbl_password.setObjectName(u"lbl_password")
        self.lbl_password.setGeometry(QRect(60, 116, 140, 30))
        self.txt_password = QLineEdit(Form)
        self.txt_password.setObjectName(u"txt_password")
        self.txt_password.setGeometry(QRect(200, 116, 300, 30))
        self.txt_password.setEchoMode(QLineEdit.Password)
        self.btn_ingresar = QPushButton(Form)
        self.btn_ingresar.setObjectName(u"btn_ingresar")
        self.btn_ingresar.setGeometry(QRect(200, 170, 300, 38))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Inicio de Sesi\u00f3n - Bodega D&T", None))
        self.lbl_titulo.setText(QCoreApplication.translate("Form", u"BODEGA D&T \u2014 CONTROL DE ACCESO", None))
        self.lbl_usuario.setText(QCoreApplication.translate("Form", u"DNI:", None))
        self.txt_usuario.setPlaceholderText(QCoreApplication.translate("Form", u"Ej. 12345678", None))
        self.lbl_password.setText(QCoreApplication.translate("Form", u"Contrase\u00f1a:", None))
        self.btn_ingresar.setText(QCoreApplication.translate("Form", u"Ingresar al Sistema", None))
    # retranslateUi

