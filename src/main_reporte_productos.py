import sys
from PySide6.QtWidgets import QApplication
# [Semana 25] Abre el Reporte de Productos (Rioja) (sin login)
from views.producto_reporte_view import ProductoReporteView


def principal():
    aplicacion = QApplication(sys.argv)
    ventana = ProductoReporteView()
    ventana.show()
    sys.exit(aplicacion.exec())


if __name__ == "__main__":
    principal()
