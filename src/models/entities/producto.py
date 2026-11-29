# [Semana 19] Clase pura de dominio: refleja un registro de la tabla `productos`
class Producto:

    def __init__(
        self,
        id_producto: int = None,
        codigo_barras: str = "",
        nombre_producto: str = "",
        precio_producto: float = 0.0,
        stock_actual: int = 0,
        stock_minimo: int = 0,
        categoria_id: int = None
    ):
        self.id_producto = id_producto
        self.codigo_barras = codigo_barras
        self.nombre_producto = nombre_producto
        self.precio_producto = precio_producto
        self.stock_actual = stock_actual
        self.stock_minimo = stock_minimo
        self.categoria_id = categoria_id

    def __repr__(self) -> str:
        return f"<Producto id={self.id_producto}>"
