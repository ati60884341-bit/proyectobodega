from models.entities.usuario import Usuario


# [Semana 19] Clase HIJA de Usuario: refleja la tabla `empleados`.
# Hereda identidad y acceso (DNI, nombres, clave_hash, rol) y añade sus datos de contacto.
class Empleado(Usuario):

    def __init__(
        self,
        id_usuario: int = None,
        dni: str = "",
        nombres: str = "",
        apellidos: str = "",
        clave_hash: str = "",
        rol: str = "CAJERO",
        estado: str = "Activo",
        telefono: str = None,
        correo: str = None
    ):
        # 1. Inicializa la parte heredada (Usuario)
        super().__init__(id_usuario, dni, nombres, apellidos, clave_hash, rol, estado)
        # 2. Atributos propios del empleado
        self.telefono = telefono
        self.correo = correo

    def __repr__(self) -> str:
        return f"<Empleado id={self.id_usuario} dni='{self.dni}' rol='{self.rol}'>"
