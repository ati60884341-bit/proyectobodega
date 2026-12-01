# [Semana 19] Clase pura de dominio: refleja un registro de la tabla `proveedores`
class Proveedor:

    def __init__(
        self,
        id_proveedor: int = None,
        ruc: str = "",
        razon_social: str = "",
        telefono: str = ""
    ):
        self.id_proveedor = id_proveedor
        self.ruc = ruc
        self.razon_social = razon_social
        self.telefono = telefono

    def __repr__(self) -> str:
        return f"<Proveedor id={self.id_proveedor}>"
