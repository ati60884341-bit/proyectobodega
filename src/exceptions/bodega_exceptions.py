# [Semana 19] Excepción base del sistema (errores técnicos: BD, criptografía, etc.)
class BodegaException(Exception):
    pass


# [Semana 19] Error de reglas de negocio o de datos mal ingresados por el operador
class ValidacionDatosError(BodegaException):
    pass


# [Semana 23] El registro no se puede borrar físicamente: tiene registros hijos vinculados (MySQL 1451)
class IntegridadReferencialError(BodegaException):
    pass
