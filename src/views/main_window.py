from PySide6.QtWidgets import QMainWindow
from views.frm_main_ui import Ui_MainWindow
from views.empleado_list_view import EmpleadoListView    # [Semana 20]
from views.categoria_list_view import CategoriaListView    # [Semana 20]
from views.producto_list_view import ProductoListView    # [Semana 20]
from views.proveedor_list_view import ProveedorListView    # [Semana 20]
from views.cliente_list_view import ClienteListView    # [Semana 20]
from views.empleado_reporte_view import EmpleadoReporteView    # [Semana 25]
from views.categoria_reporte_view import CategoriaReporteView    # [Semana 25]
from views.producto_reporte_view import ProductoReporteView    # [Semana 25]
from views.proveedor_reporte_view import ProveedorReporteView    # [Semana 25]
from views.cliente_reporte_view import ClienteReporteView    # [Semana 25]
from views.dashboard_view import DashboardView    # [Semana 27]
from views.dashboard_empleado_view import DashboardEmpleadoView    # [Semana 27]
from views.dashboard_proveedor_view import DashboardProveedorView    # [Semana 27]
from views.dashboard_cliente_view import DashboardClienteView    # [Semana 27]


# [Semana 19] Contenedor principal de navegación (QMainWindow + barra de menús)
class MainWindow(QMainWindow, Ui_MainWindow):

    def __init__(self, usuario=None):
        super().__init__()
        self.setupUi(self)

        # [Semana 19] Referencias en memoria para que el Garbage Collector no cierre las ventanas
        self._ventana_empleados = None
        self._ventana_categorias = None
        self._ventana_productos = None
        self._ventana_proveedores = None
        self._ventana_clientes = None
        self._ventana_reporte_empleados = None
        self._ventana_reporte_categorias = None
        self._ventana_reporte_productos = None
        self._ventana_reporte_proveedores = None
        self._ventana_reporte_clientes = None
        self._ventana_dashboard = None
        self._ventana_dashboard_empleado = None
        self._ventana_dashboard_proveedor = None
        self._ventana_dashboard_cliente = None

        # [Semana 19] Menú Archivo: cierra la aplicación
        self.action_salir.triggered.connect(self.close)

        # [Semana 20] Menú Mantenimiento: el catálogo (CRUD) de cada integrante]
        self.action_empleados.triggered.connect(lambda: self._abrir_ventana('_ventana_empleados', EmpleadoListView))
        self.action_categorias.triggered.connect(lambda: self._abrir_ventana('_ventana_categorias', CategoriaListView))
        self.action_productos.triggered.connect(lambda: self._abrir_ventana('_ventana_productos', ProductoListView))
        self.action_proveedores.triggered.connect(lambda: self._abrir_ventana('_ventana_proveedores', ProveedorListView))
        self.action_clientes.triggered.connect(lambda: self._abrir_ventana('_ventana_clientes', ClienteListView))

        # [Semana 25] Menú Reportes: consultas con filtros multinivel (optimizadas en la Semana 26)]
        self.action_reporte_empleados.triggered.connect(lambda: self._abrir_ventana('_ventana_reporte_empleados', EmpleadoReporteView))
        self.action_reporte_categorias.triggered.connect(lambda: self._abrir_ventana('_ventana_reporte_categorias', CategoriaReporteView))
        self.action_reporte_productos.triggered.connect(lambda: self._abrir_ventana('_ventana_reporte_productos', ProductoReporteView))
        self.action_reporte_proveedores.triggered.connect(lambda: self._abrir_ventana('_ventana_reporte_proveedores', ProveedorReporteView))
        self.action_reporte_clientes.triggered.connect(lambda: self._abrir_ventana('_ventana_reporte_clientes', ClienteReporteView))

        # [Semana 27] Menú Tableros: tableros gerenciales con KPIs y gráficos]
        self.action_dashboard.triggered.connect(lambda: self._abrir_ventana('_ventana_dashboard', DashboardView))
        self.action_dashboard_empleado.triggered.connect(lambda: self._abrir_ventana('_ventana_dashboard_empleado', DashboardEmpleadoView))
        self.action_dashboard_proveedor.triggered.connect(lambda: self._abrir_ventana('_ventana_dashboard_proveedor', DashboardProveedorView))
        self.action_dashboard_cliente.triggered.connect(lambda: self._abrir_ventana('_ventana_dashboard_cliente', DashboardClienteView))

        # [Semana 19] Regla de negocio: solo el ADMINISTRADOR administra y consulta empleados
        if usuario is not None and usuario.rol != "ADMINISTRADOR":
            for accion in (self.action_empleados, self.action_reporte_empleados, self.action_dashboard_empleado):
                accion.setVisible(False)

        # [Semana 19] Barra de estado con el usuario que inició sesión
        if usuario is not None:
            self.statusBar().showMessage(f"Usuario: {usuario.nombre_completo}   |   Rol: {usuario.rol}")

    def _abrir_ventana(self, referencia: str, clase_ventana):
        """[Semana 20] Abre la ventana una sola vez; si ya está abierta, la trae al frente."""
        ventana = getattr(self, referencia)
        if ventana is None or not ventana.isVisible():
            ventana = clase_ventana()
            setattr(self, referencia, ventana)
            ventana.show()
        else:
            ventana.activateWindow()
            ventana.raise_()
