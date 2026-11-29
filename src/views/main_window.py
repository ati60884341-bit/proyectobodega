from PySide6.QtWidgets import QMainWindow
from views.frm_main_ui import Ui_MainWindow
from views.cliente_list_view import ClienteListView


# [Semana 19] Contenedor principal de navegación (QMainWindow + barra de menús)
class MainWindow(QMainWindow, Ui_MainWindow):

    def __init__(self, usuario=None):
        super().__init__()
        self.setupUi(self)

        # [Semana 19] Referencias en memoria para que el Garbage Collector no cierre las ventanas
        self._ventana_clientes = None

        # [Semana 19] Menú Archivo: cierra la aplicación
        self.action_salir.triggered.connect(self.close)

        # [Semana 19] Menú Mantenimiento: cada QAction abre el catálogo de un integrante
        self.action_clientes.triggered.connect(self._abrir_modulo_clientes)


        # [Semana 25] (PENDIENTE DEL EQUIPO) Menú Reportes: aquí cada integrante conecta su reporte

    def _abrir_modulo_clientes(self):
        """[Semana 20] Despliega o trae al frente el catálogo de Clientes (Caicay)."""
        if self._ventana_clientes is None or not self._ventana_clientes.isVisible():
            self._ventana_clientes = ClienteListView()
            self._ventana_clientes.show()
        else:
            self._ventana_clientes.activateWindow()
            self._ventana_clientes.raise_()
