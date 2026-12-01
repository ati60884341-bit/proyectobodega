import sys
from PySide6.QtWidgets import QApplication
# [Semana 25] Abre el Reporte de Clientes (Caicay) (sin login)
from views.cliente_reporte_view import ClienteReporteView


def principal():
    aplicacion = QApplication(sys.argv)
    ventana = ClienteReporteView()
    ventana.show()
    sys.exit(aplicacion.exec())


if __name__ == "__main__":
    principal()
