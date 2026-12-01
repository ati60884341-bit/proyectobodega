import sys
from PySide6.QtWidgets import QApplication
# [Semana 27] Abre el Tablero Gerencial de Empleados (Tejeda) (sin login)
from views.dashboard_empleado_view import DashboardEmpleadoView


def principal():
    aplicacion = QApplication(sys.argv)
    ventana = DashboardEmpleadoView()
    ventana.show()
    sys.exit(aplicacion.exec())


if __name__ == "__main__":
    principal()
