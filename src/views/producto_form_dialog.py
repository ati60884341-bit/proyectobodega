from PySide6.QtWidgets import QDialog, QMessageBox
from PySide6.QtGui import QRegularExpressionValidator
from PySide6.QtCore import QRegularExpression

from views.frm_producto_form_ui import Ui_ProductoFormDialog
from controllers.producto_controller import ProductoController
from controllers.categoria_controller import CategoriaController
from exceptions.bodega_exceptions import ValidacionDatosError, BodegaException


# [Semana 21-22] Vista DETALLE: formulario modal unificado para Crear y Editar (principio DRY)
class ProductoFormDialog(QDialog, Ui_ProductoFormDialog):

    def __init__(self, parent=None, id_producto_editar=None):
        super().__init__(parent)
        self.setupUi(self)

        self._controlador = ProductoController()
        self._id_actual = id_producto_editar

        # [Semana 21] 1. Validadores de interfaz (máscaras sobre las cajas de texto)
        self._configurar_validadores_interfaz()

        # [Semana 21] 2. Carga dinámica del combo de categorias desde MySQL
        self._cargar_combo_categorias()

        # [Semana 22] 3. Polimorfismo de estado: la interfaz cambia según el modo
        if self._id_actual is not None:
            self.setWindowTitle("Productos - Modificar registro")
            self.lbl_titulo.setText("MODIFICAR PRODUCTO")
            self.btn_guardar.setText("Actualizar Datos")
            self._poblar_datos_para_edicion()
        else:
            self.setWindowTitle("Productos - Registrar nuevo")
            self.btn_guardar.setText("Registrar")

        # [Semana 21] 4. Señales y ranuras
        self.btn_guardar.clicked.connect(self._al_guardar)
        self.btn_cancelar.clicked.connect(self.reject)

    # [Semana 21] Restricciones y máscaras acordes a las columnas de la base de datos
    def _configurar_validadores_interfaz(self):
        self.txt_codigo_barras.setValidator(QRegularExpressionValidator(QRegularExpression(r"^[0-9]{0,20}$"), self))
        self.txt_codigo_barras.setMaxLength(20)
        self.txt_nombre_producto.setMaxLength(100)
        self.txt_precio_producto.setValidator(QRegularExpressionValidator(QRegularExpression(r"^[0-9]{1,7}([.,][0-9]{0,2})?$"), self))
        self.txt_stock_actual.setValidator(QRegularExpressionValidator(QRegularExpression(r"^[0-9]{1,6}$"), self))
        self.txt_stock_minimo.setValidator(QRegularExpressionValidator(QRegularExpression(r"^[0-9]{1,6}$"), self))

    # [Semana 21] Puebla el combo guardando el ID como dato oculto (userData)
    def _cargar_combo_categorias(self):
        try:
            lista = CategoriaController().listar_categorias()
            self.cbo_categoria_id.clear()
            self.cbo_categoria_id.addItem("-- Seleccione --", None)
            for reg in lista:
                self.cbo_categoria_id.addItem(reg['nombre'], reg['id_categoria'])
        except BodegaException as error:
            QMessageBox.critical(self, "Error de Datos", f"No se pudo cargar el catálogo: {error}")
            self.btn_guardar.setEnabled(False)

    # [Semana 22] Modo edición: recupera el registro por su ID y llena los controles
    def _poblar_datos_para_edicion(self):
        try:
            datos = self._controlador.obtener_producto_por_id(self._id_actual)
            self.txt_codigo_barras.setText(str(datos['codigo_barras'] or ''))
            self.txt_nombre_producto.setText(str(datos['nombre_producto'] or ''))
            self.txt_precio_producto.setText(f"{datos['precio_producto']:.2f}")
            self.txt_stock_actual.setText(str(datos['stock_actual'] or ''))
            self.txt_stock_minimo.setText(str(datos['stock_minimo'] or ''))
            # Mapeo inverso de la llave foránea en el QComboBox
            indice = self.cbo_categoria_id.findData(datos['categoria_id'])
            if indice >= 0:
                self.cbo_categoria_id.setCurrentIndex(indice)
            # [Semana 22] Inmutabilidad de identidad: el código de barras (clave natural) no se edita
            if datos['codigo_barras']:
                self.txt_codigo_barras.setReadOnly(True)
        except BodegaException as error:
            QMessageBox.critical(self, "Error de Persistencia", str(error))
            self.btn_guardar.setEnabled(False)

    # [Semana 21-22] Captura los datos y procesa la transacción (insertar o actualizar)
    def _al_guardar(self):
        codigo_barras = self.txt_codigo_barras.text()
        nombre_producto = self.txt_nombre_producto.text()
        precio_producto = self.txt_precio_producto.text()
        stock_actual = self.txt_stock_actual.text()
        stock_minimo = self.txt_stock_minimo.text()
        categoria_id = self.cbo_categoria_id.currentData()          # ID oculto del combo

        # [Semana 21] Validación inmediata del selector
        if categoria_id is None:
            QMessageBox.warning(self, "Validación Requerida", "Debe seleccionar una categoría.")
            self.cbo_categoria_id.setFocus()
            return

        try:
            if self._id_actual is None:
                # [Semana 21] Flujo: INSERCIÓN
                id_nuevo = self._controlador.registrar_producto(codigo_barras, nombre_producto, precio_producto, stock_actual, stock_minimo, categoria_id)
                QMessageBox.information(self, "Registro Confirmado", f"Registrado exitosamente con ID: {id_nuevo}")
            else:
                # [Semana 22] Flujo: ACTUALIZACIÓN
                self._controlador.actualizar_producto(self._id_actual, codigo_barras, nombre_producto, precio_producto, stock_actual, stock_minimo, categoria_id)
                QMessageBox.information(self, "Actualización Exitosa", "Los datos fueron modificados en el sistema.")
            self.accept()
        except ValidacionDatosError as advertencia:
            # Errores de entrada del usuario
            QMessageBox.warning(self, "Validación de Formulario", str(advertencia))
        except BodegaException as error_bd:
            # Fallas de base de datos o de la transacción
            QMessageBox.critical(self, "Falla Transaccional", str(error_bd))
