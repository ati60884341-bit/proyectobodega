import sys
from PySide6.QtWidgets import QApplication

# MODO DESARROLLO: salta el login y abre directo la ventana que estás programando.
# Deja descomentada SOLO la línea de TU tabla. (Para el sistema completo usa main.py)
from views.empleado_list_view import EmpleadoListView as VistaDePrueba        # Tejeda
# from views.producto_list_view import ProductoListView as VistaDePrueba      # Rioja
# from views.categoria_list_view import CategoriaListView as VistaDePrueba    # Soto
# from views.proveedor_list_view import ProveedorListView as VistaDePrueba    # Neyra
# from views.cliente_list_view import ClienteListView as VistaDePrueba        # Caicay


def main():
    app = QApplication(sys.argv)
    print("[DEV MODE] Saltando el Login. Lanzando mi ventana...")
    ventana_pruebas = VistaDePrueba()
    ventana_pruebas.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
