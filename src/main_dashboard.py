import sys
from PySide6.QtWidgets import QApplication
# [Semana 27] Abre directo el Tablero Gerencial de Inventario (sin login)
from views.dashboard_view import DashboardView


def principal():
    aplicacion = QApplication(sys.argv)
    ventana = DashboardView()
    ventana.show()
    sys.exit(aplicacion.exec())


if __name__ == "__main__":
    principal()
