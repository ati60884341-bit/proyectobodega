# [Semana 19] Clase pura de dominio: refleja un registro de la tabla `clientes`
class Cliente:

    def __init__(
        self,
        id_cliente: int = None,
        tipo_documento: str = "",
        numero_documento: str = "",
        nombre_completo: str = "",
        telefono: str = "",
        correo: str = "",
        limite_credito: float = 0.0
    ):
        self.id_cliente = id_cliente
        self.tipo_documento = tipo_documento
        self.numero_documento = numero_documento
        self.nombre_completo = nombre_completo
        self.telefono = telefono
        self.correo = correo
        self.limite_credito = limite_credito

    def __repr__(self) -> str:
        return f"<Cliente id={self.id_cliente}>"
