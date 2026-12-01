import re
import bcrypt
from typing import List, Dict, Any
from models.empleado_model import EmpleadoModel
from models.entities.empleado import Empleado
from exceptions.bodega_exceptions import ValidacionDatosError, BodegaException


# [Semana 20] Controlador: valida reglas de negocio y orquesta la persistencia de empleados (Tejeda)
class EmpleadoController:

    def __init__(self):
        self._modelo = EmpleadoModel()

    # [Semana 20] Listar / buscar
    def listar_empleados(self, criterio: str = "") -> List[Dict[str, Any]]:
        return self._modelo.listar((criterio or "").strip())

    # [Semana 21] Registrar: sanitiza, valida y envía la entidad al DAO
    def registrar_empleado(self, dni, nombres, apellidos, telefono, correo, rol, clave_plana) -> int:
        dni, nombres, apellidos, telefono, correo, rol = self._limpiar_y_validar(dni, nombres, apellidos, telefono, correo, rol)

        # [Semana 18] Regla: contraseña mínima de 6 caracteres
        if len(clave_plana) < 6:
            raise ValidacionDatosError("La contraseña debe tener una longitud mínima de 6 caracteres.")
        # [Semana 18] Cifrado adaptativo BCrypt con factor de costo 12
        clave_hash = bcrypt.hashpw(clave_plana.encode('utf-8'), bcrypt.gensalt(rounds=12)).decode('utf-8')

        nuevo = Empleado(
            dni=dni,
            nombres=nombres,
            apellidos=apellidos,
            telefono=telefono,
            correo=correo,
            rol=rol,
            clave_hash=clave_hash
        )
        return self._modelo.registrar(nuevo)

    # [Semana 22] Actualizar: mismas reglas que registrar + ID obligatorio
    def actualizar_empleado(self, id_usuario: int, dni, nombres, apellidos, telefono, correo, rol, clave_plana) -> bool:
        if id_usuario is None or id_usuario <= 0:
            raise ValidacionDatosError("Identificador no válido.")
        dni, nombres, apellidos, telefono, correo, rol = self._limpiar_y_validar(dni, nombres, apellidos, telefono, correo, rol)

        # [Semana 22] Evaluación condicional de la contraseña: en blanco = se conserva la actual
        clave_hash = ""
        if clave_plana.strip():
            if len(clave_plana) < 6:
                raise ValidacionDatosError("La nueva contraseña debe tener un mínimo de 6 caracteres.")
            clave_hash = bcrypt.hashpw(clave_plana.encode('utf-8'), bcrypt.gensalt(rounds=12)).decode('utf-8')

        actualizado = Empleado(
            id_usuario=id_usuario,
            dni=dni,
            nombres=nombres,
            apellidos=apellidos,
            telefono=telefono,
            correo=correo,
            rol=rol,
            clave_hash=clave_hash
        )
        return self._modelo.actualizar(actualizado)

    # [Semana 22] Obtener por ID para transferirlo al formulario modal
    def obtener_empleado_por_id(self, id_usuario: int) -> Dict[str, Any]:
        if id_usuario is None or id_usuario <= 0:
            raise ValidacionDatosError("Identificador no válido.")
        datos = self._modelo.obtener_por_id(id_usuario)
        if not datos:
            raise BodegaException("El registro no fue encontrado en la base de datos.")
        return datos

    # [Semana 23] Eliminación: lógica por defecto, física si se pide (la vista decide)
    def eliminar_empleado(self, id_usuario: int, logico: bool = True) -> bool:
        if id_usuario is None or id_usuario <= 0:
            raise ValidacionDatosError("Identificador no válido.")
        # [Semana 23] Regla de seguridad: protege al Administrador Principal (ID 1)
        if id_usuario == 1:
            raise ValidacionDatosError("Operación denegada: no se puede eliminar al Administrador Principal del sistema.")
        return self._modelo.eliminar(id_usuario, logico)

    # [Semana 21] Sanitización + reglas de negocio comunes a registrar y actualizar
    def _limpiar_y_validar(self, dni, nombres, apellidos, telefono, correo, rol):
        # 1. Sanitizar: quitar espacios y normalizar
        dni = (dni or "").strip()
        nombres = " ".join((nombres or "").split())        # quita espacios repetidos
        apellidos = " ".join((apellidos or "").split())        # quita espacios repetidos
        telefono = (telefono or "").strip()
        correo = (correo or "").strip().lower()
        rol = (rol or "").strip()

        # 2. Reglas de formato y obligatoriedad
        if len(dni) != 8 or not dni.isdigit():
            raise ValidacionDatosError("El DNI debe contener exactamente 8 dígitos numéricos.")
        if not nombres:
            raise ValidacionDatosError("Nombres: es obligatorio.")
        if len(nombres) > 80:
            raise ValidacionDatosError("Nombres: máximo 80 caracteres.")
        if not apellidos:
            raise ValidacionDatosError("Apellidos: es obligatorio.")
        if len(apellidos) > 80:
            raise ValidacionDatosError("Apellidos: máximo 80 caracteres.")
        if telefono and (not telefono.isdigit() or not 6 <= len(telefono) <= 15):
            raise ValidacionDatosError("El teléfono debe tener solo números (entre 6 y 15 dígitos).")
        if correo and not re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", correo):
            raise ValidacionDatosError("El formato del correo electrónico no es válido.")
        if rol not in ['CAJERO', 'ALMACENERO', 'ADMINISTRADOR']:
            raise ValidacionDatosError("Rol: seleccione una opción válida.")

        # 3. Conversión de tipos numéricos
        pass

        # 4. Campos opcionales
        telefono = telefono or None                 # vacío se guarda como NULL
        correo = correo or None                 # vacío se guarda como NULL
        return dni, nombres, apellidos, telefono, correo, rol

    # ------------------------------------------------------------------
    # [Semana 25] Reporte con filtros multinivel
    # ------------------------------------------------------------------
    def filtrar_reporte(self, rol: str, activos: bool, criterio: str) -> list:
        # Convertimos cada CheckBox (True/False) a 1 / 0 para MySQL
        activos_int = 1 if activos else 0
        return self._modelo.filtrar_multinivel(rol, activos_int, (criterio or '').strip())

    # ------------------------------------------------------------------
    # [Semana 27] Tablero Gerencial
    # ------------------------------------------------------------------
    def obtener_estadisticas_dashboard(self, rol: str, contacto: str, activos: bool) -> dict:
        # Traduce cada CheckBox (True/False) a entero (1/0) para MySQL
        activos_int = 1 if activos else 0
        return self._modelo.obtener_estadisticas_dashboard(rol, contacto, activos_int)
