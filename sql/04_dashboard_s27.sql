-- ##############################################################################
-- [Semana 27] TABLERO GERENCIAL DE INVENTARIO (Dashboard) — Módulo 2 (Rioja + Soto)
-- MySQL hace el cálculo en el servidor con funciones de agregación (COUNT y SUM).
-- IFNULL(..., 0): si un filtro no encuentra registros devuelve 0 y no NULL.
-- ##############################################################################
USE bd_bodega;
SET NAMES utf8mb4;
DELIMITER $$

-- [Semana 27] KPI: 1 sola fila con los totales del inventario según los filtros
DROP PROCEDURE IF EXISTS sp_dashboard_estadisticas_inventario $$
CREATE PROCEDURE sp_dashboard_estadisticas_inventario(
    IN p_categoria_id    INT,          -- 0 = todas las categorías
    IN p_rango_precio    VARCHAR(20),  -- 'TODOS', 'Hasta S/ 5', 'S/ 5 a S/ 10', 'Más de S/ 10'
    IN p_solo_stock_bajo INT           -- 1 = solo productos en el mínimo o debajo
)
BEGIN
    SELECT
        COUNT(p.id_producto) AS total_productos,
        IFNULL(SUM(CASE WHEN p.stock_actual >  p.stock_minimo THEN 1 ELSE 0 END), 0) AS total_stock_normal,
        IFNULL(SUM(CASE WHEN p.stock_actual <= p.stock_minimo THEN 1 ELSE 0 END), 0) AS total_stock_bajo,
        IFNULL(SUM(p.stock_actual), 0) AS total_unidades,
        IFNULL(SUM(p.stock_actual * p.precio_producto), 0) AS valor_inventario
    FROM productos p
    WHERE (p_categoria_id = 0 OR p.categoria_id = p_categoria_id)
      AND (p_rango_precio = 'TODOS'
           OR (p_rango_precio = 'Hasta S/ 5'   AND p.precio_producto <= 5)
           OR (p_rango_precio = 'S/ 5 a S/ 10' AND p.precio_producto > 5 AND p.precio_producto <= 10)
           OR (p_rango_precio = 'Más de S/ 10' AND p.precio_producto > 10))
      AND (p_solo_stock_bajo = 0 OR p.stock_actual <= p.stock_minimo);
END $$

-- [Semana 27] Barras: cuántos productos (normales y con stock bajo) tiene cada categoría
DROP PROCEDURE IF EXISTS sp_dashboard_productos_por_categoria $$
CREATE PROCEDURE sp_dashboard_productos_por_categoria(
    IN p_categoria_id    INT,
    IN p_rango_precio    VARCHAR(20),
    IN p_solo_stock_bajo INT
)
BEGIN
    SELECT
        c.nombre AS categoria,
        IFNULL(SUM(CASE WHEN p.stock_actual >  p.stock_minimo THEN 1 ELSE 0 END), 0) AS stock_normal,
        IFNULL(SUM(CASE WHEN p.stock_actual <= p.stock_minimo THEN 1 ELSE 0 END), 0) AS stock_bajo
    FROM categorias c
    INNER JOIN productos p ON p.categoria_id = c.id_categoria
    WHERE (p_categoria_id = 0 OR c.id_categoria = p_categoria_id)
      AND (p_rango_precio = 'TODOS'
           OR (p_rango_precio = 'Hasta S/ 5'   AND p.precio_producto <= 5)
           OR (p_rango_precio = 'S/ 5 a S/ 10' AND p.precio_producto > 5 AND p.precio_producto <= 10)
           OR (p_rango_precio = 'Más de S/ 10' AND p.precio_producto > 10))
      AND (p_solo_stock_bajo = 0 OR p.stock_actual <= p.stock_minimo)
    GROUP BY c.id_categoria, c.nombre
    ORDER BY c.nombre ASC;
END $$

DELIMITER ;

-- [Semana 27] Prueba: debe devolver 1 fila con 5 columnas numéricas (sin NULL)
-- CALL sp_dashboard_estadisticas_inventario(0, 'TODOS', 0);
-- CALL sp_dashboard_productos_por_categoria(0, 'TODOS', 0);

-- ##############################################################################
-- [Semana 27] TABLERO DE TEJEDA (empleados)
-- ##############################################################################
DELIMITER $$

-- [Semana 27] Tablero Gerencial de Empleados (Tejeda): 1 sola fila con los totales
DROP PROCEDURE IF EXISTS sp_dashboard_estadisticas_empleados $$
CREATE PROCEDURE sp_dashboard_estadisticas_empleados(
    IN p_rol VARCHAR(20),       -- 'TODOS' o el rol
    IN p_contacto VARCHAR(20),  -- 'TODOS', 'CON CORREO' o 'SIN CORREO'
    IN p_solo_activos INT       -- 1 = solo activos
)
BEGIN
    SELECT
        COUNT(id_usuario) AS total_empleados,
        IFNULL(SUM(CASE WHEN es_activo = 1 THEN 1 ELSE 0 END), 0) AS total_activos,
        IFNULL(SUM(CASE WHEN es_activo = 0 THEN 1 ELSE 0 END), 0) AS total_inactivos,
        IFNULL(SUM(CASE WHEN rol = 'ADMINISTRADOR' THEN 1 ELSE 0 END), 0) AS rol_administrador,
        IFNULL(SUM(CASE WHEN rol = 'CAJERO' THEN 1 ELSE 0 END), 0) AS rol_cajero,
        IFNULL(SUM(CASE WHEN rol = 'ALMACENERO' THEN 1 ELSE 0 END), 0) AS rol_almacenero
    FROM empleados
    WHERE (p_rol = 'TODOS' OR rol = p_rol)
      AND (p_contacto = 'TODOS'
           OR (p_contacto = 'CON CORREO' AND correo IS NOT NULL)
           OR (p_contacto = 'SIN CORREO' AND correo IS NULL))
      AND (p_solo_activos = 0 OR es_activo = 1);
END $$

DELIMITER ;
