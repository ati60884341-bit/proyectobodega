import sys
from PySide6.QtWidgets import QApplication
# [Semana 27] Abre el Tablero Gerencial de Proveedores (Neyra) (sin login)
from views.dashboard_proveedor_view import DashboardProveedorView


def principal():
    aplicacion = QApplication(sys.argv)
    ventana = DashboardProveedorView()
    ventana.show()
    sys.exit(aplicacion.exec())


if __name__ == "__main__":
    principal()
