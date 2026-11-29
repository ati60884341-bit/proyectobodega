from PySide6.QtWidgets import QDialog, QMessageBox, QLineEdit

from views.frm_login_ui import Ui_Form
from controllers.auth_controller import AuthController
from exceptions.bodega_exceptions import ValidacionDatosError, BodegaException


# [Semana 19] Vista modal del login: captura credenciales y muestra la respuesta del controlador
class LoginDialog(QDialog, Ui_Form):

    def __init__(self, parent=None):
        super().__init__(parent)
        # [Semana 19] 1. Carga el diseño generado con pyside6-uic
        self.setupUi(self)
        # [Semana 19] 2. Instancia el controlador de seguridad
        self._controlador_autenticacion = AuthController()
        self.usuario_autenticado = None        # lo lee main.py cuando el login es correcto

        # [Semana 18] 3. Máscara de seguridad: la contraseña no se ve en pantalla
        self.txt_password.setEchoMode(QLineEdit.EchoMode.Password)

        # [Semana 19] 4. Señales y ranuras (Signals & Slots)
        self.btn_ingresar.clicked.connect(self._al_hacer_clic_ingresar)
        self.txt_password.returnPressed.connect(self._al_hacer_clic_ingresar)

    def _al_hacer_clic_ingresar(self):
        try:
            # [Semana 19] Delegación total de la lógica de negocio al controlador
            self.usuario_autenticado = self._controlador_autenticacion.iniciar_sesion(
                self.txt_usuario.text(), self.txt_password.text())
            self.accept()                       # QDialog.DialogCode.Accepted
        except ValidacionDatosError as advertencia:
            QMessageBox.warning(self, "Acceso Denegado", str(advertencia))
            self.txt_password.clear()
            self.txt_password.setFocus()
        except BodegaException as error_sistema:
            QMessageBox.critical(self, "Error de Sistema", str(error_sistema))
