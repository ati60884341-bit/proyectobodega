# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'frm_main.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QLabel, QMainWindow, QMenu,
    QMenuBar, QSizePolicy, QStatusBar, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(900, 520)
        self.action_salir = QAction(MainWindow)
        self.action_salir.setObjectName(u"action_salir")
        self.action_empleados = QAction(MainWindow)
        self.action_empleados.setObjectName(u"action_empleados")
        self.action_categorias = QAction(MainWindow)
        self.action_categorias.setObjectName(u"action_categorias")
        self.action_productos = QAction(MainWindow)
        self.action_productos.setObjectName(u"action_productos")
        self.action_proveedores = QAction(MainWindow)
        self.action_proveedores.setObjectName(u"action_proveedores")
        self.action_clientes = QAction(MainWindow)
        self.action_clientes.setObjectName(u"action_clientes")
        self.action_reporte_empleados = QAction(MainWindow)
        self.action_reporte_empleados.setObjectName(u"action_reporte_empleados")
        self.action_reporte_categorias = QAction(MainWindow)
        self.action_reporte_categorias.setObjectName(u"action_reporte_categorias")
        self.action_reporte_productos = QAction(MainWindow)
        self.action_reporte_productos.setObjectName(u"action_reporte_productos")
        self.action_reporte_proveedores = QAction(MainWindow)
        self.action_reporte_proveedores.setObjectName(u"action_reporte_proveedores")
        self.action_reporte_clientes = QAction(MainWindow)
        self.action_reporte_clientes.setObjectName(u"action_reporte_clientes")
        self.action_dashboard = QAction(MainWindow)
        self.action_dashboard.setObjectName(u"action_dashboard")
        self.action_dashboard_empleado = QAction(MainWindow)
        self.action_dashboard_empleado.setObjectName(u"action_dashboard_empleado")
        self.action_dashboard_proveedor = QAction(MainWindow)
        self.action_dashboard_proveedor.setObjectName(u"action_dashboard_proveedor")
        self.action_dashboard_cliente = QAction(MainWindow)
        self.action_dashboard_cliente.setObjectName(u"action_dashboard_cliente")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.lbl_bienvenida = QLabel(self.centralwidget)
        self.lbl_bienvenida.setObjectName(u"lbl_bienvenida")
        self.lbl_bienvenida.setGeometry(QRect(40, 190, 820, 40))
        font = QFont()
        font.setPointSize(18)
        font.setBold(True)
        self.lbl_bienvenida.setFont(font)
        self.lbl_bienvenida.setAlignment(Qt.AlignCenter)
        self.lbl_subtitulo = QLabel(self.centralwidget)
        self.lbl_subtitulo.setObjectName(u"lbl_subtitulo")
        self.lbl_subtitulo.setGeometry(QRect(40, 236, 820, 30))
        self.lbl_subtitulo.setAlignment(Qt.AlignCenter)
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 900, 24))
        self.menu_archivo = QMenu(self.menubar)
        self.menu_archivo.setObjectName(u"menu_archivo")
        self.menu_mantenimiento = QMenu(self.menubar)
        self.menu_mantenimiento.setObjectName(u"menu_mantenimiento")
        self.menu_reportes = QMenu(self.menubar)
        self.menu_reportes.setObjectName(u"menu_reportes")
        self.menu_tableros = QMenu(self.menubar)
        self.menu_tableros.setObjectName(u"menu_tableros")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menu_archivo.menuAction())
        self.menubar.addAction(self.menu_mantenimiento.menuAction())
        self.menubar.addAction(self.menu_reportes.menuAction())
        self.menubar.addAction(self.menu_tableros.menuAction())
        self.menu_archivo.addAction(self.action_salir)
        self.menu_mantenimiento.addAction(self.action_empleados)
        self.menu_mantenimiento.addAction(self.action_categorias)
        self.menu_mantenimiento.addAction(self.action_productos)
        self.menu_mantenimiento.addAction(self.action_proveedores)
        self.menu_mantenimiento.addAction(self.action_clientes)
        self.menu_reportes.addAction(self.action_reporte_empleados)
        self.menu_reportes.addAction(self.action_reporte_categorias)
        self.menu_reportes.addAction(self.action_reporte_productos)
        self.menu_reportes.addAction(self.action_reporte_proveedores)
        self.menu_reportes.addAction(self.action_reporte_clientes)
        self.menu_tableros.addAction(self.action_dashboard)
        self.menu_tableros.addAction(self.action_dashboard_empleado)
        self.menu_tableros.addAction(self.action_dashboard_proveedor)
        self.menu_tableros.addAction(self.action_dashboard_cliente)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Bodega D&T \u2014 Sistema de Gesti\u00f3n Comercial y Control de Abastecimiento", None))
        self.action_salir.setText(QCoreApplication.translate("MainWindow", u"Salir", None))
        self.action_empleados.setText(QCoreApplication.translate("MainWindow", u"Empleados  (Tejeda)", None))
        self.action_categorias.setText(QCoreApplication.translate("MainWindow", u"Categor\u00edas  (Soto)", None))
        self.action_productos.setText(QCoreApplication.translate("MainWindow", u"Productos  (Rioja)", None))
        self.action_proveedores.setText(QCoreApplication.translate("MainWindow", u"Proveedores  (Neyra)", None))
        self.action_clientes.setText(QCoreApplication.translate("MainWindow", u"Clientes  (Caicay)", None))
        self.action_reporte_empleados.setText(QCoreApplication.translate("MainWindow", u"Reporte de Empleados  (Tejeda)", None))
        self.action_reporte_categorias.setText(QCoreApplication.translate("MainWindow", u"Reporte de Categor\u00edas  (Soto)", None))
        self.action_reporte_productos.setText(QCoreApplication.translate("MainWindow", u"Reporte de Productos  (Rioja)", None))
        self.action_reporte_proveedores.setText(QCoreApplication.translate("MainWindow", u"Reporte de Proveedores  (Neyra)", None))
        self.action_reporte_clientes.setText(QCoreApplication.translate("MainWindow", u"Reporte de Clientes  (Caicay)", None))
        self.action_dashboard.setText(QCoreApplication.translate("MainWindow", u"Tablero de Inventario  (Rioja + Soto)", None))
        self.action_dashboard_empleado.setText(QCoreApplication.translate("MainWindow", u"Tablero de Empleados  (Tejeda)", None))
        self.action_dashboard_proveedor.setText(QCoreApplication.translate("MainWindow", u"Tablero de Proveedores  (Neyra)", None))
        self.action_dashboard_cliente.setText(QCoreApplication.translate("MainWindow", u"Tablero de Clientes  (Caicay)", None))
        self.lbl_bienvenida.setText(QCoreApplication.translate("MainWindow", u"BODEGA D&T", None))
        self.lbl_subtitulo.setText(QCoreApplication.translate("MainWindow", u"Sistema de Gesti\u00f3n Comercial y Control de Abastecimiento", None))
        self.menu_archivo.setTitle(QCoreApplication.translate("MainWindow", u"&Archivo", None))
        self.menu_mantenimiento.setTitle(QCoreApplication.translate("MainWindow", u"&Mantenimiento", None))
        self.menu_reportes.setTitle(QCoreApplication.translate("MainWindow", u"&Reportes", None))
        self.menu_tableros.setTitle(QCoreApplication.translate("MainWindow", u"&Tableros", None))
    # retranslateUi

