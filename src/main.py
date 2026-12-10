import sys
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication, QDialog
from utilidades.recurso_util import obtener_ruta_recurso
from views.login_dialog import LoginDialog
from views.main_window import MainWindow


def principal():
    aplicacion = QApplication(sys.argv)
    # [Semana 31] Icono de la aplicación en la ventana y la barra de tareas
    aplicacion.setWindowIcon(QIcon(str(obtener_ruta_recurso("assets/icons/app_icon.png"))))

    # [Semana 19] 1. Despliegue modal del control de acceso
    cuadro_login = LoginDialog()
    if cuadro_login.exec() == QDialog.DialogCode.Accepted:
        # [Semana 19] 2. Credenciales válidas: se abre la ventana principal con el usuario
        ventana_principal = MainWindow(cuadro_login.usuario_autenticado)
        ventana_principal.show()
        sys.exit(aplicacion.exec())
    else:
        # [Semana 19] Cierre limpio si el operador cancela
        sys.exit(0)


if __name__ == "__main__":
    principal()
