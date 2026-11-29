# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'frm_categoria_form.ui'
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

class Ui_CategoriaFormDialog(object):
    def setupUi(self, CategoriaFormDialog):
        if not CategoriaFormDialog.objectName():
            CategoriaFormDialog.setObjectName(u"CategoriaFormDialog")
        CategoriaFormDialog.resize(460, 182)
        self.lbl_titulo = QLabel(CategoriaFormDialog)
        self.lbl_titulo.setObjectName(u"lbl_titulo")
        self.lbl_titulo.setGeometry(QRect(20, 10, 420, 28))
        font = QFont()
        font.setPointSize(13)
        font.setBold(True)
        self.lbl_titulo.setFont(font)
        self.lbl_nombre = QLabel(CategoriaFormDialog)
        self.lbl_nombre.setObjectName(u"lbl_nombre")
        self.lbl_nombre.setGeometry(QRect(20, 50, 420, 20))
        self.txt_nombre = QLineEdit(CategoriaFormDialog)
        self.txt_nombre.setObjectName(u"txt_nombre")
        self.txt_nombre.setGeometry(QRect(20, 72, 420, 30))
        self.btn_guardar = QPushButton(CategoriaFormDialog)
        self.btn_guardar.setObjectName(u"btn_guardar")
        self.btn_guardar.setGeometry(QRect(20, 126, 200, 36))
        self.btn_cancelar = QPushButton(CategoriaFormDialog)
        self.btn_cancelar.setObjectName(u"btn_cancelar")
        self.btn_cancelar.setGeometry(QRect(240, 126, 200, 36))

        self.retranslateUi(CategoriaFormDialog)

        QMetaObject.connectSlotsByName(CategoriaFormDialog)
    # setupUi

    def retranslateUi(self, CategoriaFormDialog):
        CategoriaFormDialog.setWindowTitle(QCoreApplication.translate("CategoriaFormDialog", u"Registro de categoria", None))
        self.lbl_titulo.setText(QCoreApplication.translate("CategoriaFormDialog", u"REGISTRO DE CATEGORIA", None))
        self.lbl_nombre.setText(QCoreApplication.translate("CategoriaFormDialog", u"Nombre de la categor\u00eda:", None))
        self.btn_guardar.setText(QCoreApplication.translate("CategoriaFormDialog", u"Guardar", None))
        self.btn_cancelar.setText(QCoreApplication.translate("CategoriaFormDialog", u"Cancelar", None))
    # retranslateUi

