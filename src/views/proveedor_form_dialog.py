from PySide6.QtWidgets import QDialog, QMessageBox
from PySide6.QtGui import QRegularExpressionValidator
from PySide6.QtCore import QRegularExpression

from views.frm_proveedor_form_ui import Ui_ProveedorFormDialog
from controllers.proveedor_controller import ProveedorController
from exceptions.bodega_exceptions import ValidacionDatosError, BodegaException


# [Semana 21-22] Vista DETALLE: formulario modal unificado para Crear y Editar (principio DRY)
class ProveedorFormDialog(QDialog, Ui_ProveedorFormDialog):

    def __init__(self, parent=None, id_proveedor_editar=None):
        super().__init__(parent)
        self.setupUi(self)

        self._controlador = ProveedorController()
        self._id_actual = id_proveedor_editar

        # [Semana 21] 1. Validadores de interfaz (máscaras sobre las cajas de texto)
        self._configurar_validadores_interfaz()

        # [Semana 22] 3. Polimorfismo de estado: la interfaz cambia según el modo
        if self._id_actual is not None:
            self.setWindowTitle("Proveedores - Modificar registro")
            self.lbl_titulo.setText("MODIFICAR PROVEEDOR")
            self.btn_guardar.setText("Actualizar Datos")
            self._poblar_datos_para_edicion()
        else:
            self.setWindowTitle("Proveedores - Registrar nuevo")
            self.btn_guardar.setText("Registrar")

        # [Semana 21] 4. Señales y ranuras
        self.btn_guardar.clicked.connect(self._al_guardar)
        self.btn_cancelar.clicked.connect(self.reject)

    # [Semana 21] Restricciones y máscaras acordes a las columnas de la base de datos
    def _configurar_validadores_interfaz(self):
        # RUC: exclusivamente números, 11 dígitos
        self.txt_ruc.setValidator(QRegularExpressionValidator(QRegularExpression(r"^[0-9]{11}$"), self))
        self.txt_ruc.setMaxLength(11)
        self.txt_razon_social.setMaxLength(120)
        self.txt_telefono.setValidator(QRegularExpressionValidator(QRegularExpression(r"^[0-9]{0,15}$"), self))
        self.txt_telefono.setMaxLength(15)

    # [Semana 22] Modo edición: recupera el registro por su ID y llena los controles
    def _poblar_datos_para_edicion(self):
        try:
            datos = self._controlador.obtener_proveedor_por_id(self._id_actual)
            self.txt_ruc.setText(str(datos['ruc'] or ''))
            self.txt_razon_social.setText(str(datos['razon_social'] or ''))
            self.txt_telefono.setText(str(datos['telefono'] or ''))

            # [Semana 22] Inmutabilidad de identidad: la clave natural no se edita
            self.txt_ruc.setReadOnly(True)
        except BodegaException as error:
            QMessageBox.critical(self, "Error de Persistencia", str(error))
            self.btn_guardar.setEnabled(False)

    # [Semana 21-22] Captura los datos y procesa la transacción (insertar o actualizar)
    def _al_guardar(self):
        ruc = self.txt_ruc.text()
        razon_social = self.txt_razon_social.text()
        telefono = self.txt_telefono.text()

        try:
            if self._id_actual is None:
                # [Semana 21] Flujo: INSERCIÓN
                id_nuevo = self._controlador.registrar_proveedor(ruc, razon_social, telefono)
                QMessageBox.information(self, "Registro Confirmado", f"Registrado exitosamente con ID: {id_nuevo}")
            else:
                # [Semana 22] Flujo: ACTUALIZACIÓN
                self._controlador.actualizar_proveedor(self._id_actual, ruc, razon_social, telefono)
                QMessageBox.information(self, "Actualización Exitosa", "Los datos fueron modificados en el sistema.")
            self.accept()
        except ValidacionDatosError as advertencia:
            # Errores de entrada del usuario
            QMessageBox.warning(self, "Validación de Formulario", str(advertencia))
        except BodegaException as error_bd:
            # Fallas de base de datos o de la transacción
            QMessageBox.critical(self, "Falla Transaccional", str(error_bd))
