from typing import Optional
from database.conexion_bd import ConexionBD
from models.entities.usuario import Usuario
from exceptions.bodega_exceptions import BodegaException


# [Semana 19] Capa DAO de autenticación
class UsuarioModel:

    @staticmethod
    def buscar_por_dni(dni: str) -> Optional[Usuario]:
        """[Semana 19] Consulta 'sp_obtener_empleado_por_dni' (del equipo) y mapea a Usuario."""
        conexion = None
        cursor = None
        usuario_encontrado: Optional[Usuario] = None
        try:
            conexion = ConexionBD.obtener_conexion()
            cursor = conexion.cursor(dictionary=True)

            # [Semana 20] Parámetro en tupla estricta (dni,) -> protegido contra SQL Injection
            cursor.callproc('sp_obtener_empleado_por_dni', (dni,))

            for resultado in cursor.stored_results():
                fila = resultado.fetchone()
                if fila:
                    usuario_encontrado = Usuario(
                        id_usuario=fila['id_usuario'],
                        dni=fila['dni'],
                        nombres=fila['nombres'],
                        apellidos=fila['apellidos'],
                        clave_hash=fila['clave_hash'],
                        rol=fila['rol'],
                        estado='Activo' if fila['es_activo'] == 1 else 'Inactivo'
                    )
            return usuario_encontrado
        except Exception as error_persistencia:
            raise BodegaException(f"Error en la capa de datos de autenticación: {error_persistencia}")
        finally:
            if cursor is not None:
                cursor.close()
            if conexion is not None and conexion.is_connected():
                conexion.close()
