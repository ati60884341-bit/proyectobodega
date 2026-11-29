import bcrypt
from models.usuario_model import UsuarioModel
from models.entities.usuario import Usuario
from exceptions.bodega_exceptions import ValidacionDatosError, BodegaException


# [Semana 18] Controlador de autenticación: reglas de negocio + verificación BCrypt
class AuthController:

    def __init__(self):
        self._modelo_usuario = UsuarioModel()

    def iniciar_sesion(self, dni_ingresado: str, clave_ingresada: str) -> Usuario:
        dni_limpio = dni_ingresado.strip()
        clave_limpia = clave_ingresada.strip()

        # [Semana 18] 1. Regla: campos obligatorios
        if not dni_limpio or not clave_limpia:
            raise ValidacionDatosError("Debe ingresar su DNI y su contraseña.")

        # [Semana 19] 2. Recupera la entidad desde MySQL vía DAO
        usuario = self._modelo_usuario.buscar_por_dni(dni_limpio)

        # [Semana 18] 3. Regla defensiva: mismo mensaje si no existe o está inactivo
        if not usuario or usuario.estado != "Activo":
            raise ValidacionDatosError("Credenciales incorrectas o usuario inactivo.")

        # [Semana 18] 4. BCrypt trabaja con bytes (UTF-8)
        clave_bytes = clave_limpia.encode('utf-8')
        hash_guardado_bytes = usuario.clave_hash.encode('utf-8')
        try:
            # [Semana 18] checkpw extrae el Salt del hash guardado y compara en memoria
            clave_es_valida = bcrypt.checkpw(clave_bytes, hash_guardado_bytes)
        except Exception as error_criptografico:
            raise BodegaException(f"Falla en el motor de seguridad criptográfica: {error_criptografico}")

        if not clave_es_valida:
            raise ValidacionDatosError("Credenciales incorrectas o usuario inactivo.")
        return usuario
