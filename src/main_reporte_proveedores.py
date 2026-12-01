import sys
from PySide6.QtWidgets import QApplication
# [Semana 25] Abre el Reporte de Proveedores (Neyra) (sin login)
from views.proveedor_reporte_view import ProveedorReporteView


def principal():
    aplicacion = QApplication(sys.argv)
    ventana = ProveedorReporteView()
    ventana.show()
    sys.exit(aplicacion.exec())


if __name__ == "__main__":
    principal()
