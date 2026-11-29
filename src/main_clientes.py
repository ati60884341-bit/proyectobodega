import sys
from PySide6.QtWidgets import QApplication
# [Semana 20] Abre directo el catálogo de Clientes (Caicay), sin login
from views.cliente_list_view import ClienteListView


def principal():
    aplicacion = QApplication(sys.argv)
    ventana = ClienteListView()
    ventana.show()
    sys.exit(aplicacion.exec())


if __name__ == "__main__":
    principal()
