# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'frm_empleado_form.ui'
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

class Ui_EmpleadoFormDialog(object):
    def setupUi(self, EmpleadoFormDialog):
        if not EmpleadoFormDialog.objectName():
            EmpleadoFormDialog.setObjectName(u"EmpleadoFormDialog")
        EmpleadoFormDialog.resize(460, 554)
        self.lbl_titulo = QLabel(EmpleadoFormDialog)
        self.lbl_titulo.setObjectName(u"lbl_titulo")
        self.lbl_titulo.setGeometry(QRect(20, 10, 420, 28))
        font = QFont()
        font.setPointSize(13)
        font.setBold(True)
        self.lbl_titulo.setFont(font)
        self.lbl_dni = QLabel(EmpleadoFormDialog)
        self.lbl_dni.setObjectName(u"lbl_dni")
        self.lbl_dni.setGeometry(QRect(20, 50, 420, 20))
        self.txt_dni = QLineEdit(EmpleadoFormDialog)
        self.txt_dni.setObjectName(u"txt_dni")
        self.txt_dni.setGeometry(QRect(20, 72, 420, 30))
        self.lbl_nombres = QLabel(EmpleadoFormDialog)
        self.lbl_nombres.setObjectName(u"lbl_nombres")
        self.lbl_nombres.setGeometry(QRect(20, 112, 420, 20))
        self.txt_nombres = QLineEdit(EmpleadoFormDialog)
        self.txt_nombres.setObjectName(u"txt_nombres")
        self.txt_nombres.setGeometry(QRect(20, 134, 420, 30))
        self.lbl_apellidos = QLabel(EmpleadoFormDialog)
        self.lbl_apellidos.setObjectName(u"lbl_apellidos")
        self.lbl_apellidos.setGeometry(QRect(20, 174, 420, 20))
        self.txt_apellidos = QLineEdit(EmpleadoFormDialog)
        self.txt_apellidos.setObjectName(u"txt_apellidos")
        self.txt_apellidos.setGeometry(QRect(20, 196, 420, 30))
        self.lbl_telefono = QLabel(EmpleadoFormDialog)
        self.lbl_telefono.setObjectName(u"lbl_telefono")
        self.lbl_telefono.setGeometry(QRect(20, 236, 420, 20))
        self.txt_telefono = QLineEdit(EmpleadoFormDialog)
        self.txt_telefono.setObjectName(u"txt_telefono")
        self.txt_telefono.setGeometry(QRect(20, 258, 420, 30))
        self.lbl_correo = QLabel(EmpleadoFormDialog)
        self.lbl_correo.setObjectName(u"lbl_correo")
        self.lbl_correo.setGeometry(QRect(20, 298, 420, 20))
        self.txt_correo = QLineEdit(EmpleadoFormDialog)
        self.txt_correo.setObjectName(u"txt_correo")
        self.txt_correo.setGeometry(QRect(20, 320, 420, 30))
        self.lbl_rol = QLabel(EmpleadoFormDialog)
        self.lbl_rol.setObjectName(u"lbl_rol")
        self.lbl_rol.setGeometry(QRect(20, 360, 420, 20))
        self.cbo_rol = QComboBox(EmpleadoFormDialog)
        self.cbo_rol.addItem("")
        self.cbo_rol.addItem("")
        self.cbo_rol.addItem("")
        self.cbo_rol.setObjectName(u"cbo_rol")
        self.cbo_rol.setGeometry(QRect(20, 382, 420, 30))
        self.lbl_clave = QLabel(EmpleadoFormDialog)
        self.lbl_clave.setObjectName(u"lbl_clave")
        self.lbl_clave.setGeometry(QRect(20, 422, 420, 20))
        self.txt_clave = QLineEdit(EmpleadoFormDialog)
        self.txt_clave.setObjectName(u"txt_clave")
        self.txt_clave.setGeometry(QRect(20, 444, 420, 30))
        self.txt_clave.setEchoMode(QLineEdit.Password)
        self.btn_guardar = QPushButton(EmpleadoFormDialog)
        self.btn_guardar.setObjectName(u"btn_guardar")
        self.btn_guardar.setGeometry(QRect(20, 498, 200, 36))
        self.btn_cancelar = QPushButton(EmpleadoFormDialog)
        self.btn_cancelar.setObjectName(u"btn_cancelar")
        self.btn_cancelar.setGeometry(QRect(240, 498, 200, 36))

        self.retranslateUi(EmpleadoFormDialog)

        QMetaObject.connectSlotsByName(EmpleadoFormDialog)
    # setupUi

    def retranslateUi(self, EmpleadoFormDialog):
        EmpleadoFormDialog.setWindowTitle(QCoreApplication.translate("EmpleadoFormDialog", u"Registro de empleado", None))
        self.lbl_titulo.setText(QCoreApplication.translate("EmpleadoFormDialog", u"REGISTRO DE EMPLEADO", None))
        self.lbl_dni.setText(QCoreApplication.translate("EmpleadoFormDialog", u"DNI:", None))
        self.lbl_nombres.setText(QCoreApplication.translate("EmpleadoFormDialog", u"Nombres:", None))
        self.lbl_apellidos.setText(QCoreApplication.translate("EmpleadoFormDialog", u"Apellidos:", None))
        self.lbl_telefono.setText(QCoreApplication.translate("EmpleadoFormDialog", u"Tel\u00e9fono (opcional):", None))
        self.lbl_correo.setText(QCoreApplication.translate("EmpleadoFormDialog", u"Correo (opcional):", None))
        self.lbl_rol.setText(QCoreApplication.translate("EmpleadoFormDialog", u"Rol:", None))
        self.cbo_rol.setItemText(0, QCoreApplication.translate("EmpleadoFormDialog", u"CAJERO", None))
        self.cbo_rol.setItemText(1, QCoreApplication.translate("EmpleadoFormDialog", u"ALMACENERO", None))
        self.cbo_rol.setItemText(2, QCoreApplication.translate("EmpleadoFormDialog", u"ADMINISTRADOR", None))

        self.lbl_clave.setText(QCoreApplication.translate("EmpleadoFormDialog", u"Contrase\u00f1a:", None))
        self.btn_guardar.setText(QCoreApplication.translate("EmpleadoFormDialog", u"Guardar", None))
        self.btn_cancelar.setText(QCoreApplication.translate("EmpleadoFormDialog", u"Cancelar", None))
    # retranslateUi

