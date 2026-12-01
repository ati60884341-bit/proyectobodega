USE bd_bodega;
SET NAMES utf8mb4;
-- ==============================================================================
-- [Semana 25] PROCEDIMIENTOS DE REPORTE CON FILTROS MULTINIVEL (uno por integrante)
-- Ejecutar DESPUÉS de 03_procedimientos_s20_s23.sql
-- ==============================================================================
DELIMITER $$

-- [Semana 25] Reporte de empleados (Tejeda)
DROP PROCEDURE IF EXISTS sp_empleados_filtrar_multinivel $$
CREATE PROCEDURE sp_empleados_filtrar_multinivel(
    IN p_rol VARCHAR(20),       -- 'TODOS' para todos
    IN p_solo_activos INT,      -- 1 = solo activos, 0 = todos
    IN p_criterio VARCHAR(100)  -- DNI o apellidos
)
BEGIN
    SELECT id_usuario, dni,
           CONCAT(UPPER(apellidos), ', ', UPPER(nombres)) AS nombre_completo,
           IFNULL(telefono, '') AS telefono, rol,
           IF(es_activo = 1, 'Activo', 'Inactivo') AS estado
    FROM empleados
    WHERE (p_rol = 'TODOS' OR rol = p_rol)
      AND (p_solo_activos = 0 OR es_activo = 1)
      AND (p_criterio = '' OR dni LIKE CONCAT('%', p_criterio, '%')
           OR CONCAT(apellidos, ' ', nombres) LIKE CONCAT('%', p_criterio, '%'))
    ORDER BY apellidos ASC;
END $$

-- [Semana 25] Reporte de productos (Rioja)
DROP PROCEDURE IF EXISTS sp_productos_filtrar_multinivel $$
CREATE PROCEDURE sp_productos_filtrar_multinivel(
    IN p_categoria_id INT,      -- 0 para todas
    IN p_solo_stock_bajo INT,   -- 1 = solo los que están en el mínimo o debajo
    IN p_criterio VARCHAR(100)  -- nombre o código de barras
)
BEGIN
    SELECT p.id_producto, IFNULL(p.codigo_barras, '') AS codigo_barras, p.nombre_producto,
           c.nombre AS categoria, p.precio_producto, p.stock_actual, p.stock_minimo,
           IF(p.stock_actual <= p.stock_minimo, 'Stock bajo', 'Normal') AS estado_stock
    FROM productos p
    INNER JOIN categorias c ON p.categoria_id = c.id_categoria
    WHERE (p_categoria_id = 0 OR p.categoria_id = p_categoria_id)
      AND (p_solo_stock_bajo = 0 OR p.stock_actual <= p.stock_minimo)
      AND (p_criterio = '' OR p.nombre_producto LIKE CONCAT('%', p_criterio, '%')
           OR p.codigo_barras LIKE CONCAT('%', p_criterio, '%'))
    ORDER BY p.nombre_producto ASC;
END $$

-- [Semana 25] Reporte de categorias (Soto)
DROP PROCEDURE IF EXISTS sp_categorias_filtrar_multinivel $$
CREATE PROCEDURE sp_categorias_filtrar_multinivel(
    IN p_uso VARCHAR(20),       -- 'TODAS', 'CON PRODUCTOS' o 'SIN PRODUCTOS'
    IN p_criterio VARCHAR(100)  -- nombre de la categoría
)
BEGIN
    SELECT c.id_categoria, c.nombre,
           COUNT(p.id_producto) AS total_productos,
           IFNULL(SUM(p.stock_actual), 0) AS stock_total
    FROM categorias c
    LEFT JOIN productos p ON p.categoria_id = c.id_categoria
    WHERE (p_criterio = '' OR c.nombre LIKE CONCAT('%', p_criterio, '%'))
    GROUP BY c.id_categoria, c.nombre
    HAVING p_uso = 'TODAS'
        OR (p_uso = 'CON PRODUCTOS' AND COUNT(p.id_producto) > 0)
        OR (p_uso = 'SIN PRODUCTOS' AND COUNT(p.id_producto) = 0)
    ORDER BY c.nombre ASC;
END $$

-- [Semana 25] Reporte de proveedores (Neyra)
DROP PROCEDURE IF EXISTS sp_proveedores_filtrar_multinivel $$
CREATE PROCEDURE sp_proveedores_filtrar_multinivel(
    IN p_telefono VARCHAR(20),   -- 'TODOS', 'CON TELÉFONO' o 'SIN TELÉFONO'
    IN p_solo_con_compras INT,   -- 1 = solo los que ya nos vendieron
    IN p_criterio VARCHAR(100)   -- RUC o razón social
)
BEGIN
    SELECT pr.id_proveedor, pr.ruc, pr.razon_social,
           IF(LEFT(pr.ruc, 2) = '20', 'Empresa', 'Persona natural') AS tipo,
           IFNULL(pr.telefono, '') AS telefono,
           COUNT(co.id_compra) AS total_compras
    FROM proveedores pr
    LEFT JOIN compras co ON co.proveedor_id = pr.id_proveedor
    WHERE (p_telefono = 'TODOS'
           OR (p_telefono = 'CON TELÉFONO' AND pr.telefono IS NOT NULL)
           OR (p_telefono = 'SIN TELÉFONO' AND pr.telefono IS NULL))
      AND (p_criterio = '' OR pr.ruc LIKE CONCAT('%', p_criterio, '%')
           OR pr.razon_social LIKE CONCAT('%', p_criterio, '%'))
    GROUP BY pr.id_proveedor, pr.ruc, pr.razon_social, pr.telefono
    HAVING p_solo_con_compras = 0 OR COUNT(co.id_compra) > 0
    ORDER BY pr.razon_social ASC;
END $$

-- [Semana 25] Reporte de clientes (Caicay)
DROP PROCEDURE IF EXISTS sp_clientes_filtrar_multinivel $$
CREATE PROCEDURE sp_clientes_filtrar_multinivel(
    IN p_tipo_documento VARCHAR(5),  -- 'TODOS', 'DNI', 'RUC' o 'CE'
    IN p_solo_activos INT,           -- 1 = solo ACTIVO
    IN p_solo_con_deuda INT,         -- 1 = solo saldo_deudor > 0
    IN p_criterio VARCHAR(100)       -- documento o nombre
)
BEGIN
    SELECT id_cliente, tipo_documento, numero_documento, nombre_completo,
           limite_credito, saldo_deudor, (limite_credito - saldo_deudor) AS disponible,
           IF(estado_cliente = 'ACTIVO', 'Activo', 'Inactivo') AS estado
    FROM clientes
    WHERE (p_tipo_documento = 'TODOS' OR tipo_documento = p_tipo_documento)
      AND (p_solo_activos = 0 OR estado_cliente = 'ACTIVO')
      AND (p_solo_con_deuda = 0 OR saldo_deudor > 0)
      AND (p_criterio = '' OR numero_documento LIKE CONCAT('%', p_criterio, '%')
           OR nombre_completo LIKE CONCAT('%', p_criterio, '%'))
    ORDER BY nombre_completo ASC;
END $$

DELIMITER ;
