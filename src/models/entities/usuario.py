# [Semana 19] Clase PADRE de dominio: datos de identidad y acceso de quien usa el sistema.
# En bd_bodega la herencia está "colapsada": todo vive en la tabla `empleados`.
class Usuario:

    def __init__(
        self,
        id_usuario: int = None,
        dni: str = "",
        nombres: str = "",
        apellidos: str = "",
        clave_hash: str = "",
        rol: str = "",
        estado: str = "Activo"
    ):
        self.id_usuario = id_usuario
        self.dni = dni
        self.nombres = nombres
        self.apellidos = apellidos
        self.clave_hash = clave_hash      # [Semana 18] hash BCrypt (60 caracteres), nunca la clave plana
        self.rol = rol                    # 'ADMINISTRADOR' / 'CAJERO' / 'ALMACENERO'
        self.estado = estado              # 'Activo' / 'Inactivo' (columna es_activo)

    @property
    def nombre_completo(self) -> str:
        return f"{self.nombres} {self.apellidos}".strip()

    def __repr__(self) -> str:
        return f"<Usuario id={self.id_usuario} dni='{self.dni}' rol='{self.rol}'>"
