from PySide6.QtWidgets import QDialog, QMessageBox
from PySide6.QtGui import QRegularExpressionValidator
from PySide6.QtCore import QRegularExpression

from views.frm_cliente_form_ui import Ui_ClienteFormDialog
from controllers.cliente_controller import ClienteController
from exceptions.bodega_exceptions import ValidacionDatosError, BodegaException


# [Semana 21-22] Vista DETALLE: formulario modal unificado para Crear y Editar (principio DRY)
class ClienteFormDialog(QDialog, Ui_ClienteFormDialog):

    def __init__(self, parent=None, id_cliente_editar=None):
        super().__init__(parent)
        self.setupUi(self)

        self._controlador = ClienteController()
        self._id_actual = id_cliente_editar

        # [Semana 21] 1. Validadores de interfaz (máscaras sobre las cajas de texto)
        self._configurar_validadores_interfaz()

        # [Semana 22] 3. Polimorfismo de estado: la interfaz cambia según el modo
        if self._id_actual is not None:
            self.setWindowTitle("Clientes - Modificar registro")
            self.lbl_titulo.setText("MODIFICAR CLIENTE")
            self.btn_guardar.setText("Actualizar Datos")
            self._poblar_datos_para_edicion()
        else:
            self.setWindowTitle("Clientes - Registrar nuevo")
            self.btn_guardar.setText("Registrar")

        # [Semana 21] 4. Señales y ranuras
        self.btn_guardar.clicked.connect(self._al_guardar)
        self.btn_cancelar.clicked.connect(self.reject)

    # [Semana 21] Restricciones y máscaras acordes a las columnas de la base de datos
    def _configurar_validadores_interfaz(self):
        self.txt_numero_documento.setMaxLength(15)
        self.txt_nombre_completo.setMaxLength(120)
        self.txt_telefono.setValidator(QRegularExpressionValidator(QRegularExpression(r"^[0-9]{0,15}$"), self))
        self.txt_telefono.setMaxLength(15)
        self.txt_correo.setMaxLength(100)
        self.txt_limite_credito.setValidator(QRegularExpressionValidator(QRegularExpression(r"^[0-9]{1,7}([.,][0-9]{0,2})?$"), self))

    # [Semana 22] Modo edición: recupera el registro por su ID y llena los controles
    def _poblar_datos_para_edicion(self):
        try:
            datos = self._controlador.obtener_cliente_por_id(self._id_actual)
            self.cbo_tipo_documento.setCurrentText(datos['tipo_documento'])
            self.txt_numero_documento.setText(str(datos['numero_documento'] or ''))
            self.txt_nombre_completo.setText(str(datos['nombre_completo'] or ''))
            self.txt_telefono.setText(str(datos['telefono'] or ''))
            self.txt_correo.setText(str(datos['correo'] or ''))
            self.txt_limite_credito.setText(f"{datos['limite_credito']:.2f}")

            # [Semana 22] Inmutabilidad de identidad: la clave natural no se edita
            self.cbo_tipo_documento.setEnabled(False)
            self.txt_numero_documento.setReadOnly(True)
        except BodegaException as error:
            QMessageBox.critical(self, "Error de Persistencia", str(error))
            self.btn_guardar.setEnabled(False)

    # [Semana 21-22] Captura los datos y procesa la transacción (insertar o actualizar)
    def _al_guardar(self):
        tipo_documento = self.cbo_tipo_documento.currentText()
        numero_documento = self.txt_numero_documento.text()
        nombre_completo = self.txt_nombre_completo.text()
        telefono = self.txt_telefono.text()
        correo = self.txt_correo.text()
        limite_credito = self.txt_limite_credito.text()

        try:
            if self._id_actual is None:
                # [Semana 21] Flujo: INSERCIÓN
                id_nuevo = self._controlador.registrar_cliente(tipo_documento, numero_documento, nombre_completo, telefono, correo, limite_credito)
                QMessageBox.information(self, "Registro Confirmado", f"Registrado exitosamente con ID: {id_nuevo}")
            else:
                # [Semana 22] Flujo: ACTUALIZACIÓN
                self._controlador.actualizar_cliente(self._id_actual, tipo_documento, numero_documento, nombre_completo, telefono, correo, limite_credito)
                QMessageBox.information(self, "Actualización Exitosa", "Los datos fueron modificados en el sistema.")
            self.accept()
        except ValidacionDatosError as advertencia:
            # Errores de entrada del usuario
            QMessageBox.warning(self, "Validación de Formulario", str(advertencia))
        except BodegaException as error_bd:
            # Fallas de base de datos o de la transacción
            QMessageBox.critical(self, "Falla Transaccional", str(error_bd))
