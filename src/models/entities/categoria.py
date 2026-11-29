# [Semana 19] Clase pura de dominio: refleja un registro de la tabla `categorias`
class Categoria:

    def __init__(
        self,
        id_categoria: int = None,
        nombre: str = ""
    ):
        self.id_categoria = id_categoria
        self.nombre = nombre

    def __repr__(self) -> str:
        return f"<Categoria id={self.id_categoria}>"
