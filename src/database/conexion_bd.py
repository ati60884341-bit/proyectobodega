import sys
import configparser
from pathlib import Path

import mysql.connector

from exceptions.bodega_exceptions import BodegaException


# [Semana 19] Clase de conexión: un único punto para abrir la conexión a MySQL
# [Semana 31] Los datos del servidor se leen de config.ini (cada integrante usa el suyo)
class ConexionBD:

    @staticmethod
    def _obtener_ruta_config() -> Path:
        if getattr(sys, "frozen", False):
            # [Semana 31] Modo .exe: config.ini junto al ejecutable
            return Path(sys.executable).resolve().parent / "config.ini"
        # [Semana 31] Modo VS Code: config.ini en la raíz del proyecto
        return Path(__file__).resolve().parent.parent.parent / "config.ini"

    @classmethod
    def obtener_conexion(cls):
        ruta_cfg = cls._obtener_ruta_config()
        if not ruta_cfg.exists():
            raise BodegaException(
                f"No se encontró el archivo de configuración 'config.ini' en:\n{ruta_cfg}")

        try:
            # interpolation=None: permite contraseñas con '%'
            # utf-8-sig: tolera el BOM que añade el Bloc de notas
            config = configparser.ConfigParser(interpolation=None)
            config.read(ruta_cfg, encoding="utf-8-sig")
            datos = config["MYSQL"]
            return mysql.connector.connect(
                host=datos.get("host", "localhost"),
                port=datos.getint("port", 3306),
                database=datos.get("database"),
                user=datos.get("user"),
                password=datos.get("password"),
                charset="utf8mb4",
                autocommit=False)
        except Exception as error:
            raise BodegaException(f"Error de conexión con el servidor MySQL: {error}")
