# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'frm_cliente_form.ui'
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

class Ui_ClienteFormDialog(object):
    def setupUi(self, ClienteFormDialog):
        if not ClienteFormDialog.objectName():
            ClienteFormDialog.setObjectName(u"ClienteFormDialog")
        ClienteFormDialog.resize(460, 492)
        self.lbl_titulo = QLabel(ClienteFormDialog)
        self.lbl_titulo.setObjectName(u"lbl_titulo")
        self.lbl_titulo.setGeometry(QRect(20, 10, 420, 28))
        font = QFont()
        font.setPointSize(13)
        font.setBold(True)
        self.lbl_titulo.setFont(font)
        self.lbl_tipo_documento = QLabel(ClienteFormDialog)
        self.lbl_tipo_documento.setObjectName(u"lbl_tipo_documento")
        self.lbl_tipo_documento.setGeometry(QRect(20, 50, 420, 20))
        self.cbo_tipo_documento = QComboBox(ClienteFormDialog)
        self.cbo_tipo_documento.addItem("")
        self.cbo_tipo_documento.addItem("")
        self.cbo_tipo_documento.addItem("")
        self.cbo_tipo_documento.setObjectName(u"cbo_tipo_documento")
        self.cbo_tipo_documento.setGeometry(QRect(20, 72, 420, 30))
        self.lbl_numero_documento = QLabel(ClienteFormDialog)
        self.lbl_numero_documento.setObjectName(u"lbl_numero_documento")
        self.lbl_numero_documento.setGeometry(QRect(20, 112, 420, 20))
        self.txt_numero_documento = QLineEdit(ClienteFormDialog)
        self.txt_numero_documento.setObjectName(u"txt_numero_documento")
        self.txt_numero_documento.setGeometry(QRect(20, 134, 420, 30))
        self.lbl_nombre_completo = QLabel(ClienteFormDialog)
        self.lbl_nombre_completo.setObjectName(u"lbl_nombre_completo")
        self.lbl_nombre_completo.setGeometry(QRect(20, 174, 420, 20))
        self.txt_nombre_completo = QLineEdit(ClienteFormDialog)
        self.txt_nombre_completo.setObjectName(u"txt_nombre_completo")
        self.txt_nombre_completo.setGeometry(QRect(20, 196, 420, 30))
        self.lbl_telefono = QLabel(ClienteFormDialog)
        self.lbl_telefono.setObjectName(u"lbl_telefono")
        self.lbl_telefono.setGeometry(QRect(20, 236, 420, 20))
        self.txt_telefono = QLineEdit(ClienteFormDialog)
        self.txt_telefono.setObjectName(u"txt_telefono")
        self.txt_telefono.setGeometry(QRect(20, 258, 420, 30))
        self.lbl_correo = QLabel(ClienteFormDialog)
        self.lbl_correo.setObjectName(u"lbl_correo")
        self.lbl_correo.setGeometry(QRect(20, 298, 420, 20))
        self.txt_correo = QLineEdit(ClienteFormDialog)
        self.txt_correo.setObjectName(u"txt_correo")
        self.txt_correo.setGeometry(QRect(20, 320, 420, 30))
        self.lbl_limite_credito = QLabel(ClienteFormDialog)
        self.lbl_limite_credito.setObjectName(u"lbl_limite_credito")
        self.lbl_limite_credito.setGeometry(QRect(20, 360, 420, 20))
        self.txt_limite_credito = QLineEdit(ClienteFormDialog)
        self.txt_limite_credito.setObjectName(u"txt_limite_credito")
        self.txt_limite_credito.setGeometry(QRect(20, 382, 420, 30))
        self.btn_guardar = QPushButton(ClienteFormDialog)
        self.btn_guardar.setObjectName(u"btn_guardar")
        self.btn_guardar.setGeometry(QRect(20, 436, 200, 36))
        self.btn_cancelar = QPushButton(ClienteFormDialog)
        self.btn_cancelar.setObjectName(u"btn_cancelar")
        self.btn_cancelar.setGeometry(QRect(240, 436, 200, 36))

        self.retranslateUi(ClienteFormDialog)

        QMetaObject.connectSlotsByName(ClienteFormDialog)
    # setupUi

    def retranslateUi(self, ClienteFormDialog):
        ClienteFormDialog.setWindowTitle(QCoreApplication.translate("ClienteFormDialog", u"Registro de cliente", None))
        self.lbl_titulo.setText(QCoreApplication.translate("ClienteFormDialog", u"REGISTRO DE CLIENTE", None))
        self.lbl_tipo_documento.setText(QCoreApplication.translate("ClienteFormDialog", u"Tipo de documento:", None))
        self.cbo_tipo_documento.setItemText(0, QCoreApplication.translate("ClienteFormDialog", u"DNI", None))
        self.cbo_tipo_documento.setItemText(1, QCoreApplication.translate("ClienteFormDialog", u"RUC", None))
        self.cbo_tipo_documento.setItemText(2, QCoreApplication.translate("ClienteFormDialog", u"CE", None))

        self.lbl_numero_documento.setText(QCoreApplication.translate("ClienteFormDialog", u"N.\u00b0 de documento:", None))
        self.lbl_nombre_completo.setText(QCoreApplication.translate("ClienteFormDialog", u"Nombre completo:", None))
        self.lbl_telefono.setText(QCoreApplication.translate("ClienteFormDialog", u"Tel\u00e9fono (opcional):", None))
        self.lbl_correo.setText(QCoreApplication.translate("ClienteFormDialog", u"Correo (opcional):", None))
        self.lbl_limite_credito.setText(QCoreApplication.translate("ClienteFormDialog", u"L\u00edmite de cr\u00e9dito (S/):", None))
        self.btn_guardar.setText(QCoreApplication.translate("ClienteFormDialog", u"Guardar", None))
        self.btn_cancelar.setText(QCoreApplication.translate("ClienteFormDialog", u"Cancelar", None))
    # retranslateUi

