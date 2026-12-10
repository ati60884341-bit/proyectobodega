from typing import List, Dict, Any, Optional
from database.conexion_bd import ConexionBD
from models.entities.producto import Producto
from exceptions.bodega_exceptions import BodegaException, IntegridadReferencialError


# [Semana 19] Capa DAO: única responsable del acceso a datos de la tabla `productos` (Rioja)
class ProductoModel:

    # [Semana 21] Registro transaccional: el SP abre/cierra la transacción y devuelve el ID por OUT
    @staticmethod
    def registrar(producto: Producto) -> int:
        """Invoca sp_producto_registrar dentro de una transacción atómica."""
        conexion = None
        cursor = None
        try:
            conexion = ConexionBD.obtener_conexion()
            cursor = conexion.cursor()
            parametros = (
                producto.codigo_barras,
                producto.nombre_producto,
                producto.precio_producto,
                producto.stock_actual,
                producto.stock_minimo,
                producto.categoria_id,
                0  # Receptor del parámetro de salida p_id_generado
            )
            resultado = cursor.callproc('sp_producto_registrar', parametros)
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
    def obtener_por_id(id_producto: int) -> Optional[Dict[str, Any]]:
        """Ejecuta sp_producto_obtener_por_id y retorna un diccionario con los datos."""
        conexion = None
        cursor = None
        try:
            conexion = ConexionBD.obtener_conexion()
            cursor = conexion.cursor(dictionary=True)
            cursor.callproc('sp_producto_obtener_por_id', (id_producto,))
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
    def actualizar(producto: Producto) -> bool:
        """Ejecuta sp_producto_actualizar."""
        conexion = None
        cursor = None
        try:
            conexion = ConexionBD.obtener_conexion()
            cursor = conexion.cursor()
            parametros = (
                producto.id_producto,
                producto.codigo_barras,
                producto.nombre_producto,
                producto.precio_producto,
                producto.stock_actual,
                producto.stock_minimo,
                producto.categoria_id
            )
            cursor.callproc('sp_producto_actualizar', parametros)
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
        """Ejecuta sp_productos_listar con el criterio en tupla estricta (protegido contra SQL Injection)."""
        conexion = None
        cursor = None
        try:
            conexion = ConexionBD.obtener_conexion()
            cursor = conexion.cursor(dictionary=True)
            cursor.callproc('sp_productos_listar', (criterio,))
            for resultado in cursor.stored_results():
                return resultado.fetchall()
            return []
        except Exception as error:
            raise BodegaException(f"Error al listar productos: {error}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    # [Semana 23] Borrado físico con control de integridad referencial (1451)
    @staticmethod
    def eliminar(id_producto: int) -> bool:
        """Borra el registro. Si otra tabla lo usa, MySQL lanza 1451 y se informa al usuario."""
        conexion = None
        cursor = None
        try:
            conexion = ConexionBD.obtener_conexion()
            cursor = conexion.cursor()
            cursor.callproc('sp_producto_eliminar_fisico', (id_producto,))
            conexion.commit()
            return True
        except Exception as error:
            # [Semana 23] Ante cualquier fallo se deshace la transacción (rollback)
            if conexion and conexion.is_connected():
                conexion.rollback()
            if "1451" in str(error) or "foreign key" in str(error).lower():
                raise IntegridadReferencialError(
                    "Integridad Referencial: no se puede eliminar porque tiene registros vinculados "
                    "en otras tablas."
                )
            raise BodegaException(f"Error al eliminar: {error}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    # ------------------------------------------------------------------
    # [Semana 27] Tablero Gerencial: métodos de agregación para el Dashboard
    # ------------------------------------------------------------------
    @staticmethod
    def obtener_estadisticas_dashboard(categoria_id: int, rango_precio: str, solo_stock_bajo: int) -> dict:
        """[Semana 27] Ejecuta el SP de agregación y retorna un diccionario con los 5 indicadores:
        total_productos, total_stock_normal, total_stock_bajo, total_unidades, valor_inventario."""
        conexion = None
        cursor = None
        try:
            conexion = ConexionBD.obtener_conexion()
            # dictionary=True: MySQL devuelve cada fila como {'columna': valor}
            cursor = conexion.cursor(dictionary=True)
            parametros = (categoria_id, rango_precio, solo_stock_bajo)
            cursor.callproc('sp_dashboard_estadisticas_inventario', parametros)
            for resultado in cursor.stored_results():
                fila = resultado.fetchone()
                return fila if fila else {}
            return {}
        except Exception as error:
            raise BodegaException(f"Error en DAO al consultar estadísticas: {error}")
        finally:
            # [Semana 27] Regla de oro en producción: cerrar siempre cursor y conexión en finally
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    @staticmethod
    def obtener_productos_por_categoria(categoria_id: int, rango_precio: str, solo_stock_bajo: int) -> list:
        """[Semana 27] Una fila por categoría con sus productos normales y con stock bajo (para las barras)."""
        conexion = None
        cursor = None
        try:
            conexion = ConexionBD.obtener_conexion()
            cursor = conexion.cursor(dictionary=True)
            cursor.callproc('sp_dashboard_productos_por_categoria', (categoria_id, rango_precio, solo_stock_bajo))
            for resultado in cursor.stored_results():
                return resultado.fetchall()
            return []
        except Exception as error:
            raise BodegaException(f"Error en DAO al agrupar por categoría: {error}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    # ------------------------------------------------------------------
    # [Semana 25] Reporte: filtro multinivel (combinación de filtros en un solo SP)
    # ------------------------------------------------------------------
    @staticmethod
    def filtrar_multinivel(categoria_id, solo_stock_bajo, criterio) -> List[Dict[str, Any]]:
        """[Semana 25] Ejecuta sp_productos_filtrar_multinivel con parámetros en tupla (protegido contra SQL Injection)."""
        conexion = None
        cursor = None
        try:
            conexion = ConexionBD.obtener_conexion()
            cursor = conexion.cursor(dictionary=True)
            cursor.callproc('sp_productos_filtrar_multinivel', (categoria_id, solo_stock_bajo, criterio,))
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
