from typing import List, Dict, Any
from models.producto_model import ProductoModel
from models.entities.producto import Producto
from exceptions.bodega_exceptions import ValidacionDatosError, BodegaException


# [Semana 20] Controlador: valida reglas de negocio y orquesta la persistencia de productos (Rioja)
class ProductoController:

    def __init__(self):
        self._modelo = ProductoModel()

    # [Semana 20] Listar / buscar
    def listar_productos(self, criterio: str = "") -> List[Dict[str, Any]]:
        return self._modelo.listar((criterio or "").strip())

    # [Semana 21] Registrar: sanitiza, valida y envía la entidad al DAO
    def registrar_producto(self, codigo_barras, nombre_producto, precio_producto, stock_actual, stock_minimo, categoria_id) -> int:
        codigo_barras, nombre_producto, precio_producto, stock_actual, stock_minimo, categoria_id = self._limpiar_y_validar(codigo_barras, nombre_producto, precio_producto, stock_actual, stock_minimo, categoria_id)

        nuevo = Producto(
            codigo_barras=codigo_barras,
            nombre_producto=nombre_producto,
            precio_producto=precio_producto,
            stock_actual=stock_actual,
            stock_minimo=stock_minimo,
            categoria_id=categoria_id
        )
        return self._modelo.registrar(nuevo)

    # [Semana 22] Actualizar: mismas reglas que registrar + ID obligatorio
    def actualizar_producto(self, id_producto: int, codigo_barras, nombre_producto, precio_producto, stock_actual, stock_minimo, categoria_id) -> bool:
        if id_producto is None or id_producto <= 0:
            raise ValidacionDatosError("Identificador no válido.")
        codigo_barras, nombre_producto, precio_producto, stock_actual, stock_minimo, categoria_id = self._limpiar_y_validar(codigo_barras, nombre_producto, precio_producto, stock_actual, stock_minimo, categoria_id)

        actualizado = Producto(
            id_producto=id_producto,
            codigo_barras=codigo_barras,
            nombre_producto=nombre_producto,
            precio_producto=precio_producto,
            stock_actual=stock_actual,
            stock_minimo=stock_minimo,
            categoria_id=categoria_id
        )
        return self._modelo.actualizar(actualizado)

    # [Semana 22] Obtener por ID para transferirlo al formulario modal
    def obtener_producto_por_id(self, id_producto: int) -> Dict[str, Any]:
        if id_producto is None or id_producto <= 0:
            raise ValidacionDatosError("Identificador no válido.")
        datos = self._modelo.obtener_por_id(id_producto)
        if not datos:
            raise BodegaException("El registro no fue encontrado en la base de datos.")
        return datos

    # [Semana 23] Eliminación física (si tiene registros vinculados, el DAO lanza IntegridadReferencialError)
    def eliminar_producto(self, id_producto: int) -> bool:
        if id_producto is None or id_producto <= 0:
            raise ValidacionDatosError("Identificador no válido.")
        return self._modelo.eliminar(id_producto)

    # [Semana 21] Sanitización + reglas de negocio comunes a registrar y actualizar
    def _limpiar_y_validar(self, codigo_barras, nombre_producto, precio_producto, stock_actual, stock_minimo, categoria_id):
        # 1. Sanitizar: quitar espacios y normalizar
        codigo_barras = (codigo_barras or "").strip()
        nombre_producto = " ".join((nombre_producto or "").split())        # quita espacios repetidos
        precio_producto = str(precio_producto).strip()
        stock_actual = str(stock_actual).strip()
        stock_minimo = str(stock_minimo).strip()

        # 2. Reglas de formato y obligatoriedad
        if codigo_barras and (not codigo_barras.isdigit() or not 8 <= len(codigo_barras) <= 20):
            raise ValidacionDatosError("El código de barras debe tener solo números (8 a 20 dígitos).")
        if not nombre_producto:
            raise ValidacionDatosError("Nombre del producto: es obligatorio.")
        if len(nombre_producto) > 100:
            raise ValidacionDatosError("Nombre del producto: máximo 100 caracteres.")
        if categoria_id is None or categoria_id <= 0:
            raise ValidacionDatosError("Debe seleccionar una categoría válida.")

        # Regla de negocio: el nombre del producto debe ser descriptivo
        if len(nombre_producto) < 3:
            raise ValidacionDatosError("El nombre del producto debe tener al menos 3 caracteres.")
        # 3. Conversión de tipos numéricos
        try:
            precio_producto = round(float(precio_producto.replace(",", ".")), 2)
        except ValueError:
            raise ValidacionDatosError("Precio de venta: debe ser un número (ej. 12.50).")
        if precio_producto <= 0:
            raise ValidacionDatosError("Precio de venta: debe ser mayor que cero.")
        try:
            stock_actual = int(stock_actual)
        except ValueError:
            raise ValidacionDatosError("Stock actual: debe ser un número entero.")
        if stock_actual < 0:
            raise ValidacionDatosError("Stock actual: no puede ser negativo.")
        try:
            stock_minimo = int(stock_minimo)
        except ValueError:
            raise ValidacionDatosError("Stock mínimo: debe ser un número entero.")
        if stock_minimo < 0:
            raise ValidacionDatosError("Stock mínimo: no puede ser negativo.")

        # 4. Campos opcionales
        codigo_barras = codigo_barras or None                 # vacío se guarda como NULL
        return codigo_barras, nombre_producto, precio_producto, stock_actual, stock_minimo, categoria_id

    # ------------------------------------------------------------------
    # [Semana 27] Tablero Gerencial: la Vista nunca llama al Modelo, siempre pasa por aquí
    # ------------------------------------------------------------------
    def obtener_estadisticas_dashboard(self, categoria_id: int, rango_precio: str, solo_stock_bajo: bool) -> dict:
        """[Semana 27] Traduce el CheckBox (True/False) a entero (1/0) y pide los totales al DAO."""
        bajo_int = 1 if solo_stock_bajo else 0
        return self._modelo.obtener_estadisticas_dashboard(categoria_id or 0, rango_precio, bajo_int)

    def obtener_productos_por_categoria(self, categoria_id: int, rango_precio: str, solo_stock_bajo: bool) -> list:
        """[Semana 27] Datos agrupados por categoría para el gráfico de barras."""
        bajo_int = 1 if solo_stock_bajo else 0
        return self._modelo.obtener_productos_por_categoria(categoria_id or 0, rango_precio, bajo_int)

    # ------------------------------------------------------------------
    # [Semana 25] Reporte con filtros multinivel
    # ------------------------------------------------------------------
    def filtrar_reporte(self, categoria_id: int, stock_bajo: bool, criterio: str) -> list:
        # Convertimos cada CheckBox (True/False) a 1 / 0 para MySQL
        stock_bajo_int = 1 if stock_bajo else 0
        return self._modelo.filtrar_multinivel(categoria_id or 0, stock_bajo_int, (criterio or '').strip())
