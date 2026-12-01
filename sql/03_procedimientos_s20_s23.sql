-- ==============================================================================
-- BODEGA D&T — PROCEDIMIENTOS S20 a S23 (modelo rioja-biblioteca)
-- NO borra ni modifica tablas ni datos: se ejecuta DESPUÉS de bd_bodega.sql y
-- procedimientos.sql del equipo, sobre la base existente.
--   [Semana 20] listar / buscar (Top 20)
--   [Semana 21] registrar en transacción con parámetro OUT p_id_generado
--   [Semana 22] obtener por id + actualizar en transacción (ACID)
--   [Semana 23] eliminar: lógico (desactivar) o físico (falla con 1451 si tiene historial)
-- ==============================================================================
USE bd_bodega;
SET NAMES utf8mb4;

DELIMITER $$

-- ##############################################################################
-- MÓDULO 1 — EMPLEADOS (Tejeda)
-- ##############################################################################

-- [Semana 20] Lista los empleados (Top 20) filtrando por DNI, nombres, apellidos o correo
DROP PROCEDURE IF EXISTS sp_empleados_listar $$
CREATE PROCEDURE sp_empleados_listar(IN p_criterio VARCHAR(100))
BEGIN
    DECLARE v_criterio VARCHAR(100);
    SET v_criterio = IFNULL(TRIM(p_criterio), '');

    SELECT id_usuario, dni, nombres, apellidos,
           CONCAT(apellidos, ', ', nombres) AS nombre_completo,
           IFNULL(telefono, '') AS telefono, IFNULL(correo, '') AS correo, rol,
           IF(es_activo = 1, 'Activo', 'Inactivo') AS estado
    FROM empleados
    WHERE v_criterio = ''
       OR dni       LIKE CONCAT('%', v_criterio, '%')
       OR nombres   LIKE CONCAT('%', v_criterio, '%')
       OR apellidos LIKE CONCAT('%', v_criterio, '%')
       OR correo    LIKE CONCAT('%', v_criterio, '%')
    ORDER BY id_usuario DESC
    LIMIT 20;
END $$

-- [Semana 22] Devuelve un empleado por su ID oculto (para llenar el formulario de edición)
DROP PROCEDURE IF EXISTS sp_empleado_obtener_por_id $$
CREATE PROCEDURE sp_empleado_obtener_por_id(IN p_id_usuario INT)
BEGIN
    SELECT id_usuario, dni, nombres, apellidos, telefono, correo, rol, es_activo
    FROM empleados
    WHERE id_usuario = p_id_usuario;
END $$

-- [Semana 21] Registro transaccional: valida duplicados y devuelve el ID por el parámetro OUT
DROP PROCEDURE IF EXISTS sp_empleado_registrar $$
CREATE PROCEDURE sp_empleado_registrar(
    IN  p_dni         CHAR(8),
    IN  p_nombres     VARCHAR(80),
    IN  p_apellidos   VARCHAR(80),
    IN  p_telefono    VARCHAR(15),
    IN  p_correo      VARCHAR(100),
    IN  p_rol         VARCHAR(20),
    IN  p_clave_hash  VARCHAR(255),
    OUT p_id_generado INT
)
BEGIN
    -- Si algo falla, se deshace todo y el error llega a Python
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;

    IF EXISTS (SELECT 1 FROM empleados WHERE dni = p_dni) THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'El DNI ingresado ya pertenece a otro empleado.';
    END IF;
    IF p_correo IS NOT NULL AND EXISTS (SELECT 1 FROM empleados WHERE correo = p_correo) THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'El correo ya está asignado a otro empleado.';
    END IF;

    INSERT INTO empleados (clave_hash, es_activo, dni, nombres, apellidos, telefono, correo, rol)
    VALUES (p_clave_hash, 1, p_dni, p_nombres, p_apellidos, p_telefono, p_correo, p_rol);

    SET p_id_generado = LAST_INSERT_ID();
    COMMIT;
END $$

-- [Semana 22] Actualización transaccional (ACID). p_clave_hash = '' conserva la contraseña actual
DROP PROCEDURE IF EXISTS sp_empleado_actualizar $$
CREATE PROCEDURE sp_empleado_actualizar(
    IN p_id_usuario INT,
    IN p_dni        CHAR(8),
    IN p_nombres    VARCHAR(80),
    IN p_apellidos  VARCHAR(80),
    IN p_telefono   VARCHAR(15),
    IN p_correo     VARCHAR(100),
    IN p_rol        VARCHAR(20),
    IN p_clave_hash VARCHAR(255)
)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;

    -- Validación defensiva: el DNI y el correo no pueden chocar con OTRO empleado
    IF EXISTS (SELECT 1 FROM empleados WHERE dni = p_dni AND id_usuario <> p_id_usuario) THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'El DNI ingresado pertenece a otro empleado.';
    END IF;
    IF p_correo IS NOT NULL AND EXISTS (SELECT 1 FROM empleados WHERE correo = p_correo AND id_usuario <> p_id_usuario) THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'El correo ya está asignado a otro empleado.';
    END IF;

    IF p_clave_hash = '' THEN
        -- Se conserva la contraseña (hash BCrypt) anterior
        UPDATE empleados SET dni = p_dni, nombres = p_nombres, apellidos = p_apellidos,
               telefono = p_telefono, correo = p_correo, rol = p_rol
        WHERE id_usuario = p_id_usuario;
    ELSE
        -- Se guarda el nuevo hash que calculó el controlador
        UPDATE empleados SET dni = p_dni, nombres = p_nombres, apellidos = p_apellidos,
               telefono = p_telefono, correo = p_correo, rol = p_rol, clave_hash = p_clave_hash
        WHERE id_usuario = p_id_usuario;
    END IF;

    COMMIT;
END $$

-- [Semana 23] Baja lógica: desactiva el acceso y conserva el historial (ventas, compras)
DROP PROCEDURE IF EXISTS sp_empleado_eliminar_logico $$
CREATE PROCEDURE sp_empleado_eliminar_logico(IN p_id_usuario INT)
BEGIN
    UPDATE empleados SET es_activo = 0 WHERE id_usuario = p_id_usuario;
END $$

-- [Semana 23] Borrado físico: falla con el error 1451 si el empleado tiene ventas o compras
DROP PROCEDURE IF EXISTS sp_empleado_eliminar_fisico $$
CREATE PROCEDURE sp_empleado_eliminar_fisico(IN p_id_usuario INT)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;
    START TRANSACTION;
    DELETE FROM empleados WHERE id_usuario = p_id_usuario;
    COMMIT;
END $$


-- ##############################################################################
-- MÓDULO 2 — CATEGORÍAS (Soto)
-- ##############################################################################

-- [Semana 20] Lista las categorías con cuántos productos tiene cada una (Top 20)
DROP PROCEDURE IF EXISTS sp_categorias_listar $$
CREATE PROCEDURE sp_categorias_listar(IN p_criterio VARCHAR(100))
BEGIN
    DECLARE v_criterio VARCHAR(100);
    SET v_criterio = IFNULL(TRIM(p_criterio), '');

    SELECT c.id_categoria, c.nombre, COUNT(p.id_producto) AS total_productos
    FROM categorias c
    LEFT JOIN productos p ON p.categoria_id = c.id_categoria
    WHERE v_criterio = '' OR c.nombre LIKE CONCAT('%', v_criterio, '%')
    GROUP BY c.id_categoria, c.nombre
    ORDER BY c.id_categoria DESC
    LIMIT 20;
END $$

-- [Semana 22] Devuelve una categoría por su ID oculto
DROP PROCEDURE IF EXISTS sp_categoria_obtener_por_id $$
CREATE PROCEDURE sp_categoria_obtener_por_id(IN p_id_categoria INT)
BEGIN
    SELECT id_categoria, nombre FROM categorias WHERE id_categoria = p_id_categoria;
END $$

-- [Semana 21] Registro transaccional con parámetro OUT
DROP PROCEDURE IF EXISTS sp_categoria_registrar $$
CREATE PROCEDURE sp_categoria_registrar(IN p_nombre VARCHAR(60), OUT p_id_generado INT)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;
    START TRANSACTION;

    IF EXISTS (SELECT 1 FROM categorias WHERE nombre = p_nombre) THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Ya existe una categoría con ese nombre.';
    END IF;

    INSERT INTO categorias (nombre) VALUES (p_nombre);
    SET p_id_generado = LAST_INSERT_ID();
    COMMIT;
END $$

-- [Semana 22] Actualización transaccional
DROP PROCEDURE IF EXISTS sp_categoria_actualizar $$
CREATE PROCEDURE sp_categoria_actualizar(IN p_id_categoria INT, IN p_nombre VARCHAR(60))
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;
    START TRANSACTION;

    IF EXISTS (SELECT 1 FROM categorias WHERE nombre = p_nombre AND id_categoria <> p_id_categoria) THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Ya existe otra categoría con ese nombre.';
    END IF;

    UPDATE categorias SET nombre = p_nombre WHERE id_categoria = p_id_categoria;
    COMMIT;
END $$

-- [Semana 23] Borrado físico: falla con 1451 si la categoría tiene productos
DROP PROCEDURE IF EXISTS sp_categoria_eliminar_fisico $$
CREATE PROCEDURE sp_categoria_eliminar_fisico(IN p_id_categoria INT)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;
    START TRANSACTION;
    DELETE FROM categorias WHERE id_categoria = p_id_categoria;
    COMMIT;
END $$


-- ##############################################################################
-- MÓDULO 2 — PRODUCTOS (Rioja)
-- ##############################################################################

-- [Semana 20] Lista los productos (Top 20) con su categoría y el estado del stock
DROP PROCEDURE IF EXISTS sp_productos_listar $$
CREATE PROCEDURE sp_productos_listar(IN p_criterio VARCHAR(100))
BEGIN
    DECLARE v_criterio VARCHAR(100);
    SET v_criterio = IFNULL(TRIM(p_criterio), '');

    SELECT p.id_producto, IFNULL(p.codigo_barras, '') AS codigo_barras, p.nombre_producto,
           p.precio_producto, p.stock_actual, p.stock_minimo, p.categoria_id,
           c.nombre AS categoria,
           IF(p.stock_actual <= p.stock_minimo, 'Stock bajo', 'Normal') AS estado_stock
    FROM productos p
    INNER JOIN categorias c ON p.categoria_id = c.id_categoria
    WHERE v_criterio = ''
       OR p.codigo_barras   LIKE CONCAT('%', v_criterio, '%')
       OR p.nombre_producto LIKE CONCAT('%', v_criterio, '%')
       OR c.nombre          LIKE CONCAT('%', v_criterio, '%')
    ORDER BY p.id_producto DESC
    LIMIT 20;
END $$

-- [Semana 22] Devuelve un producto por su ID oculto
DROP PROCEDURE IF EXISTS sp_producto_obtener_por_id $$
CREATE PROCEDURE sp_producto_obtener_por_id(IN p_id_producto INT)
BEGIN
    SELECT id_producto, codigo_barras, nombre_producto, precio_producto,
           stock_actual, stock_minimo, categoria_id
    FROM productos WHERE id_producto = p_id_producto;
END $$

-- [Semana 21] Registro transaccional con parámetro OUT
DROP PROCEDURE IF EXISTS sp_producto_registrar $$
CREATE PROCEDURE sp_producto_registrar(
    IN  p_codigo_barras VARCHAR(20),
    IN  p_nombre        VARCHAR(100),
    IN  p_precio        DECIMAL(10,2),
    IN  p_stock_actual  INT,
    IN  p_stock_minimo  INT,
    IN  p_categoria_id  INT,
    OUT p_id_generado   INT
)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;
    START TRANSACTION;

    IF p_codigo_barras IS NOT NULL AND EXISTS (SELECT 1 FROM productos WHERE codigo_barras = p_codigo_barras) THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'El código de barras ya pertenece a otro producto.';
    END IF;
    IF NOT EXISTS (SELECT 1 FROM categorias WHERE id_categoria = p_categoria_id) THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'La categoría seleccionada no existe.';
    END IF;

    INSERT INTO productos (codigo_barras, nombre_producto, precio_producto, stock_actual, stock_minimo, categoria_id)
    VALUES (p_codigo_barras, p_nombre, p_precio, p_stock_actual, p_stock_minimo, p_categoria_id);
    SET p_id_generado = LAST_INSERT_ID();
    COMMIT;
END $$

-- [Semana 22] Actualización transaccional
DROP PROCEDURE IF EXISTS sp_producto_actualizar $$
CREATE PROCEDURE sp_producto_actualizar(
    IN p_id_producto   INT,
    IN p_codigo_barras VARCHAR(20),
    IN p_nombre        VARCHAR(100),
    IN p_precio        DECIMAL(10,2),
    IN p_stock_actual  INT,
    IN p_stock_minimo  INT,
    IN p_categoria_id  INT
)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;
    START TRANSACTION;

    IF p_codigo_barras IS NOT NULL AND EXISTS (
        SELECT 1 FROM productos WHERE codigo_barras = p_codigo_barras AND id_producto <> p_id_producto) THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'El código de barras ya pertenece a otro producto.';
    END IF;

    UPDATE productos SET codigo_barras = p_codigo_barras, nombre_producto = p_nombre,
           precio_producto = p_precio, stock_actual = p_stock_actual,
           stock_minimo = p_stock_minimo, categoria_id = p_categoria_id
    WHERE id_producto = p_id_producto;
    COMMIT;
END $$

-- [Semana 23] Borrado físico: falla con 1451 si el producto ya se vendió o se compró
DROP PROCEDURE IF EXISTS sp_producto_eliminar_fisico $$
CREATE PROCEDURE sp_producto_eliminar_fisico(IN p_id_producto INT)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;
    START TRANSACTION;
    DELETE FROM productos WHERE id_producto = p_id_producto;
    COMMIT;
END $$


-- ##############################################################################
-- MÓDULO 3 — PROVEEDORES (Neyra)
-- ##############################################################################

-- [Semana 20] Lista los proveedores (Top 20) con cuántas compras se le hicieron
DROP PROCEDURE IF EXISTS sp_proveedores_listar $$
CREATE PROCEDURE sp_proveedores_listar(IN p_criterio VARCHAR(100))
BEGIN
    DECLARE v_criterio VARCHAR(100);
    SET v_criterio = IFNULL(TRIM(p_criterio), '');

    SELECT pr.id_proveedor, pr.ruc, pr.razon_social, IFNULL(pr.telefono, '') AS telefono,
           COUNT(co.id_compra) AS total_compras
    FROM proveedores pr
    LEFT JOIN compras co ON co.proveedor_id = pr.id_proveedor
    WHERE v_criterio = ''
       OR pr.ruc          LIKE CONCAT('%', v_criterio, '%')
       OR pr.razon_social LIKE CONCAT('%', v_criterio, '%')
    GROUP BY pr.id_proveedor, pr.ruc, pr.razon_social, pr.telefono
    ORDER BY pr.id_proveedor DESC
    LIMIT 20;
END $$

-- [Semana 22] Devuelve un proveedor por su ID oculto
DROP PROCEDURE IF EXISTS sp_proveedor_obtener_por_id $$
CREATE PROCEDURE sp_proveedor_obtener_por_id(IN p_id_proveedor INT)
BEGIN
    SELECT id_proveedor, ruc, razon_social, telefono FROM proveedores WHERE id_proveedor = p_id_proveedor;
END $$

-- [Semana 21] Registro transaccional con parámetro OUT
DROP PROCEDURE IF EXISTS sp_proveedor_registrar $$
CREATE PROCEDURE sp_proveedor_registrar(
    IN  p_ruc          CHAR(11),
    IN  p_razon_social VARCHAR(120),
    IN  p_telefono     VARCHAR(15),
    OUT p_id_generado  INT
)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;
    START TRANSACTION;

    IF EXISTS (SELECT 1 FROM proveedores WHERE ruc = p_ruc) THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'El RUC ingresado ya pertenece a otro proveedor.';
    END IF;

    INSERT INTO proveedores (ruc, razon_social, telefono) VALUES (p_ruc, p_razon_social, p_telefono);
    SET p_id_generado = LAST_INSERT_ID();
    COMMIT;
END $$

-- [Semana 22] Actualización transaccional
DROP PROCEDURE IF EXISTS sp_proveedor_actualizar $$
CREATE PROCEDURE sp_proveedor_actualizar(
    IN p_id_proveedor INT,
    IN p_ruc          CHAR(11),
    IN p_razon_social VARCHAR(120),
    IN p_telefono     VARCHAR(15)
)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;
    START TRANSACTION;

    IF EXISTS (SELECT 1 FROM proveedores WHERE ruc = p_ruc AND id_proveedor <> p_id_proveedor) THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'El RUC ingresado pertenece a otro proveedor.';
    END IF;

    UPDATE proveedores SET ruc = p_ruc, razon_social = p_razon_social, telefono = p_telefono
    WHERE id_proveedor = p_id_proveedor;
    COMMIT;
END $$

-- [Semana 23] Borrado físico: falla con 1451 si el proveedor tiene compras registradas
DROP PROCEDURE IF EXISTS sp_proveedor_eliminar_fisico $$
CREATE PROCEDURE sp_proveedor_eliminar_fisico(IN p_id_proveedor INT)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;
    START TRANSACTION;
    DELETE FROM proveedores WHERE id_proveedor = p_id_proveedor;
    COMMIT;
END $$


-- ##############################################################################
-- MÓDULO 4 — CLIENTES (Caicay)
-- ##############################################################################

-- [Semana 20] Lista los clientes (Top 20) con su límite de crédito y deuda actual
DROP PROCEDURE IF EXISTS sp_clientes_listar $$
CREATE PROCEDURE sp_clientes_listar(IN p_criterio VARCHAR(100))
BEGIN
    DECLARE v_criterio VARCHAR(100);
    SET v_criterio = IFNULL(TRIM(p_criterio), '');

    SELECT id_cliente, tipo_documento, numero_documento, nombre_completo,
           IFNULL(telefono, '') AS telefono, IFNULL(correo, '') AS correo,
           limite_credito, saldo_deudor,
           IF(estado_cliente = 'ACTIVO', 'Activo', 'Inactivo') AS estado
    FROM clientes
    WHERE v_criterio = ''
       OR numero_documento LIKE CONCAT('%', v_criterio, '%')
       OR nombre_completo  LIKE CONCAT('%', v_criterio, '%')
    ORDER BY id_cliente DESC
    LIMIT 20;
END $$

-- [Semana 22] Devuelve un cliente por su ID oculto
DROP PROCEDURE IF EXISTS sp_cliente_obtener_por_id $$
CREATE PROCEDURE sp_cliente_obtener_por_id(IN p_id_cliente INT)
BEGIN
    SELECT id_cliente, tipo_documento, numero_documento, nombre_completo, telefono, correo,
           limite_credito, saldo_deudor, estado_cliente
    FROM clientes WHERE id_cliente = p_id_cliente;
END $$

-- [Semana 21] Registro transaccional con parámetro OUT
DROP PROCEDURE IF EXISTS sp_cliente_registrar $$
CREATE PROCEDURE sp_cliente_registrar(
    IN  p_tipo_documento   VARCHAR(5),
    IN  p_numero_documento VARCHAR(15),
    IN  p_nombre_completo  VARCHAR(120),
    IN  p_telefono         VARCHAR(15),
    IN  p_correo           VARCHAR(100),
    IN  p_limite_credito   DECIMAL(10,2),
    OUT p_id_generado      INT
)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;
    START TRANSACTION;

    IF EXISTS (SELECT 1 FROM clientes WHERE tipo_documento = p_tipo_documento
                                        AND numero_documento = p_numero_documento) THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Ya existe un cliente con ese documento.';
    END IF;

    INSERT INTO clientes (tipo_documento, numero_documento, nombre_completo, telefono, correo, limite_credito)
    VALUES (p_tipo_documento, p_numero_documento, p_nombre_completo, p_telefono, p_correo, p_limite_credito);
    SET p_id_generado = LAST_INSERT_ID();
    COMMIT;
END $$

-- [Semana 22] Actualización transaccional (regla: el límite no puede quedar debajo de la deuda)
DROP PROCEDURE IF EXISTS sp_cliente_actualizar $$
CREATE PROCEDURE sp_cliente_actualizar(
    IN p_id_cliente       INT,
    IN p_tipo_documento   VARCHAR(5),
    IN p_numero_documento VARCHAR(15),
    IN p_nombre_completo  VARCHAR(120),
    IN p_telefono         VARCHAR(15),
    IN p_correo           VARCHAR(100),
    IN p_limite_credito   DECIMAL(10,2)
)
BEGIN
    DECLARE v_saldo DECIMAL(10,2);
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;
    START TRANSACTION;

    IF EXISTS (SELECT 1 FROM clientes WHERE tipo_documento = p_tipo_documento
                 AND numero_documento = p_numero_documento AND id_cliente <> p_id_cliente) THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'El documento pertenece a otro cliente.';
    END IF;

    SELECT saldo_deudor INTO v_saldo FROM clientes WHERE id_cliente = p_id_cliente FOR UPDATE;
    IF p_limite_credito < v_saldo THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'El límite de crédito no puede ser menor que la deuda actual del cliente.';
    END IF;

    UPDATE clientes SET tipo_documento = p_tipo_documento, numero_documento = p_numero_documento,
           nombre_completo = p_nombre_completo, telefono = p_telefono, correo = p_correo,
           limite_credito = p_limite_credito
    WHERE id_cliente = p_id_cliente;
    COMMIT;
END $$

-- [Semana 23] Baja lógica: el cliente queda INACTIVO y se conserva su historial
DROP PROCEDURE IF EXISTS sp_cliente_eliminar_logico $$
CREATE PROCEDURE sp_cliente_eliminar_logico(IN p_id_cliente INT)
BEGIN
    UPDATE clientes SET estado_cliente = 'INACTIVO' WHERE id_cliente = p_id_cliente;
END $$

-- [Semana 23] Borrado físico: falla con 1451 si el cliente tiene ventas o créditos
DROP PROCEDURE IF EXISTS sp_cliente_eliminar_fisico $$
CREATE PROCEDURE sp_cliente_eliminar_fisico(IN p_id_cliente INT)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;
    START TRANSACTION;
    DELETE FROM clientes WHERE id_cliente = p_id_cliente;
    COMMIT;
END $$

DELIMITER ;
