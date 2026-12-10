from typing import List, Dict, Any
from models.categoria_model import CategoriaModel
from models.entities.categoria import Categoria
from exceptions.bodega_exceptions import ValidacionDatosError, BodegaException


# [Semana 20] Controlador: valida reglas de negocio y orquesta la persistencia de categorias (Soto)
class CategoriaController:

    def __init__(self):
        self._modelo = CategoriaModel()

    # [Semana 20] Listar / buscar
    def listar_categorias(self, criterio: str = "") -> List[Dict[str, Any]]:
        return self._modelo.listar((criterio or "").strip())

    # [Semana 21] Registrar: sanitiza, valida y envía la entidad al DAO
    def registrar_categoria(self, nombre) -> int:
        nombre, = self._limpiar_y_validar(nombre)

        nuevo = Categoria(
            nombre=nombre
        )
        return self._modelo.registrar(nuevo)

    # [Semana 22] Actualizar: mismas reglas que registrar + ID obligatorio
    def actualizar_categoria(self, id_categoria: int, nombre) -> bool:
        if id_categoria is None or id_categoria <= 0:
            raise ValidacionDatosError("Identificador no válido.")
        nombre, = self._limpiar_y_validar(nombre)

        actualizado = Categoria(
            id_categoria=id_categoria,
            nombre=nombre
        )
        return self._modelo.actualizar(actualizado)

    # [Semana 22] Obtener por ID para transferirlo al formulario modal
    def obtener_categoria_por_id(self, id_categoria: int) -> Dict[str, Any]:
        if id_categoria is None or id_categoria <= 0:
            raise ValidacionDatosError("Identificador no válido.")
        datos = self._modelo.obtener_por_id(id_categoria)
        if not datos:
            raise BodegaException("El registro no fue encontrado en la base de datos.")
        return datos

    # [Semana 23] Eliminación física (si tiene registros vinculados, el DAO lanza IntegridadReferencialError)
    def eliminar_categoria(self, id_categoria: int) -> bool:
        if id_categoria is None or id_categoria <= 0:
            raise ValidacionDatosError("Identificador no válido.")
        return self._modelo.eliminar(id_categoria)

    # [Semana 21] Sanitización + reglas de negocio comunes a registrar y actualizar
    def _limpiar_y_validar(self, nombre):
        # 1. Sanitizar: quitar espacios y normalizar
        nombre = " ".join((nombre or "").split())        # quita espacios repetidos

        # 2. Reglas de formato y obligatoriedad
        if not nombre:
            raise ValidacionDatosError("Nombre de la categoría: es obligatorio.")
        if len(nombre) > 60:
            raise ValidacionDatosError("Nombre de la categoría: máximo 60 caracteres.")

        # Regla de negocio: nombre entre 3 y 60 caracteres, con la primera letra en mayúscula
        if len(nombre) < 3:
            raise ValidacionDatosError("El nombre de la categoría debe tener al menos 3 caracteres.")
        nombre = nombre[0].upper() + nombre[1:]
        # 3. Conversión de tipos numéricos
        pass

        # 4. Campos opcionales
        pass
        return nombre,

    # ------------------------------------------------------------------
    # [Semana 25] Reporte con filtros multinivel
    # ------------------------------------------------------------------
    def filtrar_reporte(self, uso: str, solo_stock_bajo: bool, criterio: str) -> list:
        # Sin checkboxes que convertir
        return self._modelo.filtrar_multinivel(uso, 1 if solo_stock_bajo else 0, (criterio or '').strip())
