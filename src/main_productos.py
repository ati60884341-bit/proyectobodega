import sys
from PySide6.QtWidgets import QApplication
# [Semana 20] Abre directo el catálogo de Productos (Rioja), sin login
from views.producto_list_view import ProductoListView


def principal():
    aplicacion = QApplication(sys.argv)
    ventana = ProductoListView()
    ventana.show()
    sys.exit(aplicacion.exec())


if __name__ == "__main__":
    principal()
