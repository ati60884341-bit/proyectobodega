from typing import List, Dict, Any, Optional
from database.conexion_bd import ConexionBD
from models.entities.cliente import Cliente
from exceptions.bodega_exceptions import BodegaException, IntegridadReferencialError


# [Semana 19] Capa DAO: única responsable del acceso a datos de la tabla `clientes` (Caicay)
class ClienteModel:

    # [Semana 21] Registro transaccional: el SP abre/cierra la transacción y devuelve el ID por OUT
    @staticmethod
    def registrar(cliente: Cliente) -> int:
        """Invoca sp_cliente_registrar dentro de una transacción atómica."""
        conexion = None
        cursor = None
        try:
            conexion = ConexionBD.obtener_conexion()
            cursor = conexion.cursor()
            parametros = (
                cliente.tipo_documento,
                cliente.numero_documento,
                cliente.nombre_completo,
                cliente.telefono,
                cliente.correo,
                cliente.limite_credito,
                0  # Receptor del parámetro de salida p_id_generado
            )
            resultado = cursor.callproc('sp_cliente_registrar', parametros)
            # [Semana 21] callproc devuelve la tupla con el parámetro OUT ya lleno (posición 6)
            # [Semana 21] Confirma la transacción en Python (commit)
            conexion.commit()
            return resultado[6]
        except Exception as error:
            # [Semana 21] Ante cualquier fallo se deshace la transacción (rollback)
            if conexion and conexion.is_connected():
                conexion.rollback()
            # [Semana 21] Si el SP lanzó un SIGNAL (45000) mostramos solo su mensaje
            if getattr(error, "sqlstate", None) == "45000":
                raise BodegaException(error.msg)
            raise BodegaException(f"Error transaccional al registrar: {error}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    # [Semana 22] Obtener por ID: devuelve un diccionario para llenar el formulario de edición
    @staticmethod
    def obtener_por_id(id_cliente: int) -> Optional[Dict[str, Any]]:
        """Ejecuta sp_cliente_obtener_por_id y retorna un diccionario con los datos."""
        conexion = None
        cursor = None
        try:
            conexion = ConexionBD.obtener_conexion()
            cursor = conexion.cursor(dictionary=True)
            cursor.callproc('sp_cliente_obtener_por_id', (id_cliente,))
            for resultado in cursor.stored_results():
                return resultado.fetchone()
            return None
        except Exception as error:
            raise BodegaException(f"Error al consultar por ID: {error}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    # [Semana 22] Actualización bajo control transaccional ACID (el SP hace COMMIT o ROLLBACK)
    @staticmethod
    def actualizar(cliente: Cliente) -> bool:
        """Ejecuta sp_cliente_actualizar."""
        conexion = None
        cursor = None
        try:
            conexion = ConexionBD.obtener_conexion()
            cursor = conexion.cursor()
            parametros = (
                cliente.id_cliente,
                cliente.tipo_documento,
                cliente.numero_documento,
                cliente.nombre_completo,
                cliente.telefono,
                cliente.correo,
                cliente.limite_credito
            )
            cursor.callproc('sp_cliente_actualizar', parametros)
            # [Semana 22] Confirma la transacción en Python (commit)
            conexion.commit()
            return True
        except Exception as error:
            # [Semana 22] Ante cualquier fallo se deshace la transacción (rollback)
            if conexion and conexion.is_connected():
                conexion.rollback()
            if getattr(error, "sqlstate", None) == "45000":
                raise BodegaException(error.msg)
            raise BodegaException(f"Falla transaccional al actualizar: {error}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    # [Semana 20] Listar / buscar: catálogo filtrado con límite de seguridad (Top 20)
    @staticmethod
    def listar(criterio: str = "") -> List[Dict[str, Any]]:
        """Ejecuta sp_clientes_listar con el criterio en tupla estricta (protegido contra SQL Injection)."""
        conexion = None
        cursor = None
        try:
            conexion = ConexionBD.obtener_conexion()
            cursor = conexion.cursor(dictionary=True)
            cursor.callproc('sp_clientes_listar', (criterio,))
            for resultado in cursor.stored_results():
                return resultado.fetchall()
            return []
        except Exception as error:
            raise BodegaException(f"Error al listar clientes: {error}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    # [Semana 23] Eliminación lógica / física con control de integridad referencial (1451)
    @staticmethod
    def eliminar(id_cliente: int, logico: bool = True) -> bool:
        """Baja lógica (desactiva) o borrado físico controlando las llaves foráneas."""
        conexion = None
        cursor = None
        try:
            conexion = ConexionBD.obtener_conexion()
            cursor = conexion.cursor()
            if logico:
                cursor.callproc('sp_cliente_eliminar_logico', (id_cliente,))
            else:
                cursor.callproc('sp_cliente_eliminar_fisico', (id_cliente,))
            # El SP lógico no abre transacción propia: confirmamos el UPDATE
            conexion.commit()
            return True
        except Exception as error:
            # [Semana 23] Ante cualquier fallo se deshace la transacción (rollback)
            if conexion and conexion.is_connected():
                conexion.rollback()
            if "1451" in str(error) or "foreign key" in str(error).lower():
                raise IntegridadReferencialError(
                    "Integridad Referencial: el registro tiene operaciones históricas vinculadas "
                    "y no se puede borrar físicamente."
                )
            raise BodegaException(f"Error al eliminar: {error}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    # ------------------------------------------------------------------
    # [Semana 25] Reporte: filtro multinivel (combinación de filtros en un solo SP)
    # ------------------------------------------------------------------
    @staticmethod
    def filtrar_multinivel(tipo_documento, solo_activos, solo_con_deuda, criterio) -> List[Dict[str, Any]]:
        """[Semana 25] Ejecuta sp_clientes_filtrar_multinivel con parámetros en tupla (protegido contra SQL Injection)."""
        conexion = None
        cursor = None
        try:
            conexion = ConexionBD.obtener_conexion()
            cursor = conexion.cursor(dictionary=True)
            cursor.callproc('sp_clientes_filtrar_multinivel', (tipo_documento, solo_activos, solo_con_deuda, criterio,))
            for resultado in cursor.stored_results():
                return resultado.fetchall()
            return []
        except Exception as error:
            raise BodegaException(f"Error en DAO al filtrar el reporte: {error}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    # ------------------------------------------------------------------
    # [Semana 27] Tablero Gerencial: agregación en MySQL (COUNT, SUM, IFNULL)
    # ------------------------------------------------------------------
    @staticmethod
    def obtener_estadisticas_dashboard(tipo_documento, activos, con_deuda) -> dict:
        """[Semana 27] Ejecuta sp_dashboard_estadisticas_clientes y devuelve 1 diccionario con los totales."""
        conexion = None
        cursor = None
        try:
            conexion = ConexionBD.obtener_conexion()
            cursor = conexion.cursor(dictionary=True)
            cursor.callproc('sp_dashboard_estadisticas_clientes', (tipo_documento, activos, con_deuda,))
            for resultado in cursor.stored_results():
                fila = resultado.fetchone()
                return fila if fila else {}
            return {}
        except Exception as error:
            raise BodegaException(f"Error en DAO al consultar estadísticas: {error}")
        finally:
            # [Semana 27] Regla de oro: cerrar siempre cursor y conexión en finally
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()
