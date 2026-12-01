import sys
from PySide6.QtWidgets import QApplication
# [Semana 25] Abre el Reporte de Empleados (Tejeda) (sin login)
from views.empleado_reporte_view import EmpleadoReporteView


def principal():
    aplicacion = QApplication(sys.argv)
    ventana = EmpleadoReporteView()
    ventana.show()
    sys.exit(aplicacion.exec())


if __name__ == "__main__":
    principal()
