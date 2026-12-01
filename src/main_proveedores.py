import sys
from PySide6.QtWidgets import QApplication
# [Semana 20] Abre directo el catálogo de Proveedores (Neyra), sin login
from views.proveedor_list_view import ProveedorListView


def principal():
    aplicacion = QApplication(sys.argv)
    ventana = ProveedorListView()
    ventana.show()
    sys.exit(aplicacion.exec())


if __name__ == "__main__":
    principal()
