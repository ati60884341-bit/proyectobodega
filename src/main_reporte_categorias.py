import sys
from PySide6.QtWidgets import QApplication
# [Semana 25] Abre el Reporte de Categorías (Soto) (sin login)
from views.categoria_reporte_view import CategoriaReporteView


def principal():
    aplicacion = QApplication(sys.argv)
    ventana = CategoriaReporteView()
    ventana.show()
    sys.exit(aplicacion.exec())


if __name__ == "__main__":
    principal()
