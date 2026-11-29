import sys
from PySide6.QtWidgets import QApplication
# [Semana 20] Abre directo el catálogo de Categorías (Soto), sin login
from views.categoria_list_view import CategoriaListView


def principal():
    aplicacion = QApplication(sys.argv)
    ventana = CategoriaListView()
    ventana.show()
    sys.exit(aplicacion.exec())


if __name__ == "__main__":
    principal()
