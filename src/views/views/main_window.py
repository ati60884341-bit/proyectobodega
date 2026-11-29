from PySide6.QtWidgets import QMainWindow
from views.frm_main_ui import Ui_MainWindow
# [Semana 27] Tablero Gerencial de Inventario
from views.dashboard_view import DashboardView
from views.producto_list_view import ProductoListView
from views.categoria_list_view import CategoriaListView


# [Semana 19] Contenedor principal de navegación (QMainWindow + barra de menús)
class MainWindow(QMainWindow, Ui_MainWindow):

    def __init__(self, usuario=None):
        super().__init__()
        self.setupUi(self)

        # [Semana 19] Referencias en memoria para que el Garbage Collector no cierre las ventanas
        self._ventana_productos = None
        self._ventana_categorias = None

        # [Semana 19] Menú Archivo: cierra la aplicación
        self.action_salir.triggered.connect(self.close)

        # [Semana 19] Menú Mantenimiento: cada QAction abre el catálogo de un integrante
        self.action_productos.triggered.connect(self._abrir_modulo_productos)
        self.action_categorias.triggered.connect(self._abrir_modulo_categorias)


        # [Semana 25] (PENDIENTE DEL EQUIPO) Menú Reportes: aquí cada integrante conecta su reporte

        # [Semana 27] Menú Reportes -> Tablero Estadístico (Dashboard)
        self._ventana_dashboard = None
        self.action_dashboard.triggered.connect(self._abrir_dashboard)

    def _abrir_modulo_productos(self):
        """[Semana 20] Despliega o trae al frente el catálogo de Productos (Rioja)."""
        if self._ventana_productos is None or not self._ventana_productos.isVisible():
            self._ventana_productos = ProductoListView()
            self._ventana_productos.show()
        else:
            self._ventana_productos.activateWindow()
            self._ventana_productos.raise_()

    def _abrir_modulo_categorias(self):
        """[Semana 20] Despliega o trae al frente el catálogo de Categorías (Soto)."""
        if self._ventana_categorias is None or not self._ventana_categorias.isVisible():
            self._ventana_categorias = CategoriaListView()
            self._ventana_categorias.show()
        else:
            self._ventana_categorias.activateWindow()
            self._ventana_categorias.raise_()

    def _abrir_dashboard(self):
        """[Semana 27] Abre el Tablero Gerencial evitando ventanas duplicadas en memoria."""
        if self._ventana_dashboard is None or not self._ventana_dashboard.isVisible():
            self._ventana_dashboard = DashboardView()
            self._ventana_dashboard.show()
        else:
            self._ventana_dashboard.activateWindow()
            self._ventana_dashboard.raise_()
