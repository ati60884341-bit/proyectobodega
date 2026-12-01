from PySide6.QtWidgets import QDialog, QMessageBox
from PySide6.QtGui import QRegularExpressionValidator
from PySide6.QtCore import QRegularExpression

from views.frm_categoria_form_ui import Ui_CategoriaFormDialog
from controllers.categoria_controller import CategoriaController
from exceptions.bodega_exceptions import ValidacionDatosError, BodegaException


# [Semana 21-22] Vista DETALLE: formulario modal unificado para Crear y Editar (principio DRY)
class CategoriaFormDialog(QDialog, Ui_CategoriaFormDialog):

    def __init__(self, parent=None, id_categoria_editar=None):
        super().__init__(parent)
        self.setupUi(self)

        self._controlador = CategoriaController()
        self._id_actual = id_categoria_editar

        # [Semana 21] 1. Validadores de interfaz (máscaras sobre las cajas de texto)
        self._configurar_validadores_interfaz()

        # [Semana 22] 3. Polimorfismo de estado: la interfaz cambia según el modo
        if self._id_actual is not None:
            self.setWindowTitle("Categorías - Modificar registro")
            self.lbl_titulo.setText("MODIFICAR CATEGORIA")
            self.btn_guardar.setText("Actualizar Datos")
            self._poblar_datos_para_edicion()
        else:
            self.setWindowTitle("Categorías - Registrar nuevo")
            self.btn_guardar.setText("Registrar")

        # [Semana 21] 4. Señales y ranuras
        self.btn_guardar.clicked.connect(self._al_guardar)
        self.btn_cancelar.clicked.connect(self.reject)

    # [Semana 21] Restricciones y máscaras acordes a las columnas de la base de datos
    def _configurar_validadores_interfaz(self):
        self.txt_nombre.setMaxLength(60)

    # [Semana 22] Modo edición: recupera el registro por su ID y llena los controles
    def _poblar_datos_para_edicion(self):
        try:
            datos = self._controlador.obtener_categoria_por_id(self._id_actual)
            self.txt_nombre.setText(str(datos['nombre'] or ''))
        except BodegaException as error:
            QMessageBox.critical(self, "Error de Persistencia", str(error))
            self.btn_guardar.setEnabled(False)

    # [Semana 21-22] Captura los datos y procesa la transacción (insertar o actualizar)
    def _al_guardar(self):
        nombre = self.txt_nombre.text()

        try:
            if self._id_actual is None:
                # [Semana 21] Flujo: INSERCIÓN
                id_nuevo = self._controlador.registrar_categoria(nombre)
                QMessageBox.information(self, "Registro Confirmado", f"Registrado exitosamente con ID: {id_nuevo}")
            else:
                # [Semana 22] Flujo: ACTUALIZACIÓN
                self._controlador.actualizar_categoria(self._id_actual, nombre)
                QMessageBox.information(self, "Actualización Exitosa", "Los datos fueron modificados en el sistema.")
            self.accept()
        except ValidacionDatosError as advertencia:
            # Errores de entrada del usuario
            QMessageBox.warning(self, "Validación de Formulario", str(advertencia))
        except BodegaException as error_bd:
            # Fallas de base de datos o de la transacción
            QMessageBox.critical(self, "Falla Transaccional", str(error_bd))
