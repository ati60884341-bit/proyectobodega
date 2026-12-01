from typing import List, Dict, Any
from models.proveedor_model import ProveedorModel
from models.entities.proveedor import Proveedor
from exceptions.bodega_exceptions import ValidacionDatosError, BodegaException


# [Semana 20] Controlador: valida reglas de negocio y orquesta la persistencia de proveedores (Neyra)
class ProveedorController:

    def __init__(self):
        self._modelo = ProveedorModel()

    # [Semana 20] Listar / buscar
    def listar_proveedores(self, criterio: str = "") -> List[Dict[str, Any]]:
        return self._modelo.listar((criterio or "").strip())

    # [Semana 21] Registrar: sanitiza, valida y envía la entidad al DAO
    def registrar_proveedor(self, ruc, razon_social, telefono) -> int:
        ruc, razon_social, telefono = self._limpiar_y_validar(ruc, razon_social, telefono)

        nuevo = Proveedor(
            ruc=ruc,
            razon_social=razon_social,
            telefono=telefono
        )
        return self._modelo.registrar(nuevo)

    # [Semana 22] Actualizar: mismas reglas que registrar + ID obligatorio
    def actualizar_proveedor(self, id_proveedor: int, ruc, razon_social, telefono) -> bool:
        if id_proveedor is None or id_proveedor <= 0:
            raise ValidacionDatosError("Identificador no válido.")
        ruc, razon_social, telefono = self._limpiar_y_validar(ruc, razon_social, telefono)

        actualizado = Proveedor(
            id_proveedor=id_proveedor,
            ruc=ruc,
            razon_social=razon_social,
            telefono=telefono
        )
        return self._modelo.actualizar(actualizado)

    # [Semana 22] Obtener por ID para transferirlo al formulario modal
    def obtener_proveedor_por_id(self, id_proveedor: int) -> Dict[str, Any]:
        if id_proveedor is None or id_proveedor <= 0:
            raise ValidacionDatosError("Identificador no válido.")
        datos = self._modelo.obtener_por_id(id_proveedor)
        if not datos:
            raise BodegaException("El registro no fue encontrado en la base de datos.")
        return datos

    # [Semana 23] Eliminación física (si tiene registros vinculados, el DAO lanza IntegridadReferencialError)
    def eliminar_proveedor(self, id_proveedor: int) -> bool:
        if id_proveedor is None or id_proveedor <= 0:
            raise ValidacionDatosError("Identificador no válido.")
        return self._modelo.eliminar(id_proveedor)

    # [Semana 21] Sanitización + reglas de negocio comunes a registrar y actualizar
    def _limpiar_y_validar(self, ruc, razon_social, telefono):
        # 1. Sanitizar: quitar espacios y normalizar
        ruc = (ruc or "").strip()
        razon_social = " ".join((razon_social or "").split())        # quita espacios repetidos
        telefono = (telefono or "").strip()

        # 2. Reglas de formato y obligatoriedad
        if len(ruc) != 11 or not ruc.isdigit():
            raise ValidacionDatosError("El RUC debe contener exactamente 11 dígitos numéricos.")
        # Regla de negocio (SUNAT): el RUC de empresa empieza con 20 y el de persona natural con 10
        if not ruc.startswith(("10", "20")):
            raise ValidacionDatosError("El RUC debe empezar con 10 (persona natural) o 20 (empresa).")
        if not razon_social:
            raise ValidacionDatosError("Razón social: es obligatorio.")
        if len(razon_social) > 120:
            raise ValidacionDatosError("Razón social: máximo 120 caracteres.")
        if telefono and (not telefono.isdigit() or not 6 <= len(telefono) <= 15):
            raise ValidacionDatosError("El teléfono debe tener solo números (entre 6 y 15 dígitos).")

        # 3. Conversión de tipos numéricos
        pass

        # 4. Campos opcionales
        telefono = telefono or None                 # vacío se guarda como NULL
        return ruc, razon_social, telefono

    # ------------------------------------------------------------------
    # [Semana 25] Reporte con filtros multinivel
    # ------------------------------------------------------------------
    def filtrar_reporte(self, telefono: str, con_compras: bool, criterio: str) -> list:
        # Convertimos cada CheckBox (True/False) a 1 / 0 para MySQL
        con_compras_int = 1 if con_compras else 0
        return self._modelo.filtrar_multinivel(telefono, con_compras_int, (criterio or '').strip())

    # ------------------------------------------------------------------
    # [Semana 27] Tablero Gerencial
    # ------------------------------------------------------------------
    def obtener_estadisticas_dashboard(self, tipo: str, telefono: str, con_compras: bool) -> dict:
        # Traduce cada CheckBox (True/False) a entero (1/0) para MySQL
        con_compras_int = 1 if con_compras else 0
        return self._modelo.obtener_estadisticas_dashboard(tipo, telefono, con_compras_int)
