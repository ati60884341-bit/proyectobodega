import re
from typing import List, Dict, Any
from models.cliente_model import ClienteModel
from models.entities.cliente import Cliente
from exceptions.bodega_exceptions import ValidacionDatosError, BodegaException


# [Semana 20] Controlador: valida reglas de negocio y orquesta la persistencia de clientes (Caicay)
class ClienteController:

    def __init__(self):
        self._modelo = ClienteModel()

    # [Semana 20] Listar / buscar
    def listar_clientes(self, criterio: str = "") -> List[Dict[str, Any]]:
        return self._modelo.listar((criterio or "").strip())

    # [Semana 21] Registrar: sanitiza, valida y envía la entidad al DAO
    def registrar_cliente(self, tipo_documento, numero_documento, nombre_completo, telefono, correo, limite_credito) -> int:
        tipo_documento, numero_documento, nombre_completo, telefono, correo, limite_credito = self._limpiar_y_validar(tipo_documento, numero_documento, nombre_completo, telefono, correo, limite_credito)

        nuevo = Cliente(
            tipo_documento=tipo_documento,
            numero_documento=numero_documento,
            nombre_completo=nombre_completo,
            telefono=telefono,
            correo=correo,
            limite_credito=limite_credito
        )
        return self._modelo.registrar(nuevo)

    # [Semana 22] Actualizar: mismas reglas que registrar + ID obligatorio
    def actualizar_cliente(self, id_cliente: int, tipo_documento, numero_documento, nombre_completo, telefono, correo, limite_credito) -> bool:
        if id_cliente is None or id_cliente <= 0:
            raise ValidacionDatosError("Identificador no válido.")
        tipo_documento, numero_documento, nombre_completo, telefono, correo, limite_credito = self._limpiar_y_validar(tipo_documento, numero_documento, nombre_completo, telefono, correo, limite_credito)

        actualizado = Cliente(
            id_cliente=id_cliente,
            tipo_documento=tipo_documento,
            numero_documento=numero_documento,
            nombre_completo=nombre_completo,
            telefono=telefono,
            correo=correo,
            limite_credito=limite_credito
        )
        return self._modelo.actualizar(actualizado)

    # [Semana 22] Obtener por ID para transferirlo al formulario modal
    def obtener_cliente_por_id(self, id_cliente: int) -> Dict[str, Any]:
        if id_cliente is None or id_cliente <= 0:
            raise ValidacionDatosError("Identificador no válido.")
        datos = self._modelo.obtener_por_id(id_cliente)
        if not datos:
            raise BodegaException("El registro no fue encontrado en la base de datos.")
        return datos

    # [Semana 23] Eliminación: lógica por defecto, física si se pide (la vista decide)
    def eliminar_cliente(self, id_cliente: int, logico: bool = True) -> bool:
        if id_cliente is None or id_cliente <= 0:
            raise ValidacionDatosError("Identificador no válido.")
        return self._modelo.eliminar(id_cliente, logico)

    # [Semana 21] Sanitización + reglas de negocio comunes a registrar y actualizar
    def _limpiar_y_validar(self, tipo_documento, numero_documento, nombre_completo, telefono, correo, limite_credito):
        # 1. Sanitizar: quitar espacios y normalizar
        tipo_documento = (tipo_documento or "").strip()
        numero_documento = " ".join((numero_documento or "").split())        # quita espacios repetidos
        nombre_completo = " ".join((nombre_completo or "").split())        # quita espacios repetidos
        telefono = (telefono or "").strip()
        correo = (correo or "").strip().lower()
        limite_credito = str(limite_credito).strip()

        # 2. Reglas de formato y obligatoriedad
        if tipo_documento not in ['DNI', 'RUC', 'CE']:
            raise ValidacionDatosError("Tipo de documento: seleccione una opción válida.")
        if not numero_documento:
            raise ValidacionDatosError("N.° de documento: es obligatorio.")
        if len(numero_documento) > 15:
            raise ValidacionDatosError("N.° de documento: máximo 15 caracteres.")
        if not nombre_completo:
            raise ValidacionDatosError("Nombre completo: es obligatorio.")
        if len(nombre_completo) > 120:
            raise ValidacionDatosError("Nombre completo: máximo 120 caracteres.")
        if telefono and (not telefono.isdigit() or not 6 <= len(telefono) <= 15):
            raise ValidacionDatosError("El teléfono debe tener solo números (entre 6 y 15 dígitos).")
        if correo and not re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", correo):
            raise ValidacionDatosError("El formato del correo electrónico no es válido.")

        # Regla de negocio: el largo del documento depende de su tipo
        largos = {"DNI": 8, "RUC": 11}
        if tipo_documento in largos and (not numero_documento.isdigit() or len(numero_documento) != largos[tipo_documento]):
            raise ValidacionDatosError(f"El {tipo_documento} debe tener exactamente {largos[tipo_documento]} dígitos.")
        if tipo_documento == "CE" and not 9 <= len(numero_documento) <= 12:
            raise ValidacionDatosError("El carné de extranjería debe tener entre 9 y 12 caracteres.")
        # 3. Conversión de tipos numéricos
        try:
            limite_credito = round(float(limite_credito.replace(",", ".")), 2)
        except ValueError:
            raise ValidacionDatosError("Límite de crédito: debe ser un número (ej. 12.50).")
        if limite_credito < 0:
            raise ValidacionDatosError("Límite de crédito: no puede ser negativo.")

        # 4. Campos opcionales
        telefono = telefono or None                 # vacío se guarda como NULL
        correo = correo or None                 # vacío se guarda como NULL
        return tipo_documento, numero_documento, nombre_completo, telefono, correo, limite_credito

    # ------------------------------------------------------------------
    # [Semana 25] Reporte con filtros multinivel
    # ------------------------------------------------------------------
    def filtrar_reporte(self, tipo_documento: str, activos: bool, con_deuda: bool, criterio: str) -> list:
        # Convertimos cada CheckBox (True/False) a 1 / 0 para MySQL
        activos_int = 1 if activos else 0
        con_deuda_int = 1 if con_deuda else 0
        return self._modelo.filtrar_multinivel(tipo_documento, activos_int, con_deuda_int, (criterio or '').strip())

    # ------------------------------------------------------------------
    # [Semana 27] Tablero Gerencial
    # ------------------------------------------------------------------
    def obtener_estadisticas_dashboard(self, tipo_documento: str, activos: bool, con_deuda: bool) -> dict:
        # Traduce cada CheckBox (True/False) a entero (1/0) para MySQL
        activos_int = 1 if activos else 0
        con_deuda_int = 1 if con_deuda else 0
        return self._modelo.obtener_estadisticas_dashboard(tipo_documento, activos_int, con_deuda_int)
