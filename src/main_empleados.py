import sys
from PySide6.QtWidgets import QApplication
# [Semana 20] Abre directo el catálogo de Empleados (Tejeda), sin login
from views.empleado_list_view import EmpleadoListView


def principal():
    aplicacion = QApplication(sys.argv)
    ventana = EmpleadoListView()
    ventana.show()
    sys.exit(aplicacion.exec())


if __name__ == "__main__":
    principal()
