import sys
from PySide6.QtWidgets import QApplication
# [Semana 27] Abre el Tablero Gerencial de Clientes (Caicay) (sin login)
from views.dashboard_cliente_view import DashboardClienteView


def principal():
    aplicacion = QApplication(sys.argv)
    ventana = DashboardClienteView()
    ventana.show()
    sys.exit(aplicacion.exec())


if __name__ == "__main__":
    principal()
