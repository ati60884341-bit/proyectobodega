import mysql.connector


# [Semana 19] Clase de conexión: un único punto para abrir la conexión a MySQL
class ConexionBD:

    @staticmethod
    def obtener_conexion():
        # [Semana 19] Cada integrante cambia SOLO la contraseña por la de su MySQL
        return mysql.connector.connect(
            host="localhost",
            user="root",
            password="clave_secreta_root",
            database="bd_bodega",
            charset="utf8mb4"
        )
