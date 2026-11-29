from PySide6.QtWidgets import QMainWindow
from views.frm_main_ui import Ui_MainWindow
from views.empleado_list_view import EmpleadoListView


# [Semana 19] Contenedor principal de navegación (QMainWindow + barra de menús)
class MainWindow(QMainWindow, Ui_MainWindow):

    def __init__(self, usuario=None):
        super().__init__()
        self.setupUi(self)

        # [Semana 19] Referencias en memoria para que el Garbage Collector no cierre las ventanas
        self._ventana_empleados = None

        # [Semana 19] Menú Archivo: cierra la aplicación
        self.action_salir.triggered.connect(self.close)

        # [Semana 19] Menú Mantenimiento: cada QAction abre el catálogo de un integrante
        self.action_empleados.triggered.connect(self._abrir_modulo_empleados)

        # [Semana 19] Regla de negocio: solo el ADMINISTRADOR administra empleados
        if usuario is not None and usuario.rol != "ADMINISTRADOR" and hasattr(self, "action_empleados"):
            self.action_empleados.setVisible(False)

        # [Semana 19] Barra de estado con el usuario que inició sesión
        if usuario is not None:
            self.statusBar().showMessage(f"Usuario: {usuario.nombre_completo}   |   Rol: {usuario.rol}")

        # [Semana 25] (PENDIENTE DEL EQUIPO) Menú Reportes: aquí cada integrante conecta su reporte

    def _abrir_modulo_empleados(self):
        """[Semana 20] Despliega o trae al frente el catálogo de Empleados (Tejeda)."""
        if self._ventana_empleados is None or not self._ventana_empleados.isVisible():
            self._ventana_empleados = EmpleadoListView()
            self._ventana_empleados.show()
        else:
            self._ventana_empleados.activateWindow()
            self._ventana_empleados.raise_()
