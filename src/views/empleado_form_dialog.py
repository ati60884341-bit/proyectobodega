from PySide6.QtWidgets import QDialog, QMessageBox
from PySide6.QtGui import QRegularExpressionValidator
from PySide6.QtCore import QRegularExpression

from views.frm_empleado_form_ui import Ui_EmpleadoFormDialog
from controllers.empleado_controller import EmpleadoController
from exceptions.bodega_exceptions import ValidacionDatosError, BodegaException


# [Semana 21-22] Vista DETALLE: formulario modal unificado para Crear y Editar (principio DRY)
class EmpleadoFormDialog(QDialog, Ui_EmpleadoFormDialog):

    def __init__(self, parent=None, id_empleado_editar=None):
        super().__init__(parent)
        self.setupUi(self)

        self._controlador = EmpleadoController()
        self._id_actual = id_empleado_editar

        # [Semana 21] 1. Validadores de interfaz (máscaras sobre las cajas de texto)
        self._configurar_validadores_interfaz()

        # [Semana 22] 3. Polimorfismo de estado: la interfaz cambia según el modo
        if self._id_actual is not None:
            self.setWindowTitle("Empleados - Modificar registro")
            self.lbl_titulo.setText("MODIFICAR EMPLEADO")
            self.btn_guardar.setText("Actualizar Datos")
            self._poblar_datos_para_edicion()
        else:
            self.setWindowTitle("Empleados - Registrar nuevo")
            self.btn_guardar.setText("Registrar")

        # [Semana 21] 4. Señales y ranuras
        self.btn_guardar.clicked.connect(self._al_guardar)
        self.btn_cancelar.clicked.connect(self.reject)

    # [Semana 21] Restricciones y máscaras acordes a las columnas de la base de datos
    def _configurar_validadores_interfaz(self):
        # DNI: exclusivamente números, exactamente 8 dígitos
        self.txt_dni.setValidator(QRegularExpressionValidator(QRegularExpression(r"^[0-9]{8}$"), self))
        self.txt_dni.setMaxLength(8)
        self.txt_nombres.setMaxLength(80)
        self.txt_apellidos.setMaxLength(80)
        self.txt_telefono.setValidator(QRegularExpressionValidator(QRegularExpression(r"^[0-9]{0,15}$"), self))
        self.txt_telefono.setMaxLength(15)
        self.txt_correo.setMaxLength(100)

    # [Semana 22] Modo edición: recupera el registro por su ID y llena los controles
    def _poblar_datos_para_edicion(self):
        try:
            datos = self._controlador.obtener_empleado_por_id(self._id_actual)
            self.txt_dni.setText(str(datos['dni'] or ''))
            self.txt_nombres.setText(str(datos['nombres'] or ''))
            self.txt_apellidos.setText(str(datos['apellidos'] or ''))
            self.txt_telefono.setText(str(datos['telefono'] or ''))
            self.txt_correo.setText(str(datos['correo'] or ''))
            self.cbo_rol.setCurrentText(datos['rol'])
            # [Semana 22] Mensaje orientativo de UX para la contraseña
            self.txt_clave.setPlaceholderText("Deje en blanco para conservar la clave actual")

            # [Semana 22] Inmutabilidad de identidad: la clave natural no se edita
            self.txt_dni.setReadOnly(True)
        except BodegaException as error:
            QMessageBox.critical(self, "Error de Persistencia", str(error))
            self.btn_guardar.setEnabled(False)

    # [Semana 21-22] Captura los datos y procesa la transacción (insertar o actualizar)
    def _al_guardar(self):
        dni = self.txt_dni.text()
        nombres = self.txt_nombres.text()
        apellidos = self.txt_apellidos.text()
        telefono = self.txt_telefono.text()
        correo = self.txt_correo.text()
        rol = self.cbo_rol.currentText()
        clave = self.txt_clave.text()

        try:
            if self._id_actual is None:
                # [Semana 21] Flujo: INSERCIÓN
                id_nuevo = self._controlador.registrar_empleado(dni, nombres, apellidos, telefono, correo, rol, clave)
                QMessageBox.information(self, "Registro Confirmado", f"Registrado exitosamente con ID: {id_nuevo}")
            else:
                # [Semana 22] Flujo: ACTUALIZACIÓN
                self._controlador.actualizar_empleado(self._id_actual, dni, nombres, apellidos, telefono, correo, rol, clave)
                QMessageBox.information(self, "Actualización Exitosa", "Los datos fueron modificados en el sistema.")
            self.accept()
        except ValidacionDatosError as advertencia:
            # Errores de entrada del usuario
            QMessageBox.warning(self, "Validación de Formulario", str(advertencia))
        except BodegaException as error_bd:
            # Fallas de base de datos o de la transacción
            QMessageBox.critical(self, "Falla Transaccional", str(error_bd))
