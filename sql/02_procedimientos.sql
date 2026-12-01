USE bd_bodega;
SET NAMES utf8mb4;

-- ==============================================================================
-- PROCEDIMIENTOS ALMACENADOS (SPs) - TRANSACCIONES Y CONSULTAS
-- Patrón de la clase: cada tabla tiene su sp_listar_... y su sp_registrar_...
-- Los errores de negocio se lanzan con SIGNAL SQLSTATE '45000' y el mensaje llega
-- a Python como excepción; el modelo hace commit() o rollback().
-- Este archivo se puede ejecutar más de una vez (cada SP hace DROP IF EXISTS).
-- ==============================================================================
DELIMITER //

-- ##############################################################################
-- MÓDULO 1: SEGURIDAD Y EMPLEADOS (USUARIO + EMPLEADO)
-- ##############################################################################

-- SP: Recuperar el empleado ACTIVO por su DNI (USUARIO.iniciar_sesion). MySQL NO compara
-- contraseñas: solo devuelve el registro con su hash; la validación BCrypt la hace Python.
DROP PROCEDURE IF EXISTS sp_obtener_empleado_por_dni //
CREATE PROCEDURE sp_obtener_empleado_por_dni(
    IN p_dni CHAR(8)
)
BEGIN
    SELECT id_usuario, dni, nombres, apellidos, telefono, correo, rol, es_activo, clave_hash
    FROM empleados
    WHERE dni = p_dni AND es_activo = 1
    LIMIT 1;
END //

DROP PROCEDURE IF EXISTS sp_listar_empleados //
CREATE PROCEDURE sp_listar_empleados()
BEGIN
    SELECT id_usuario, dni, nombres, apellidos, telefono, correo, rol, es_activo
    FROM empleados
    ORDER BY apellidos, nombres;
END //

-- SP: Registrar empleado. Recibe la clave YA ENCRIPTADA (hash BCrypt), nunca la clave en texto plano.
DROP PROCEDURE IF EXISTS sp_registrar_empleado //
CREATE PROCEDURE sp_registrar_empleado(
    IN p_dni CHAR(8),
    IN p_nombres VARCHAR(80),
    IN p_apellidos VARCHAR(80),
    IN p_telefono VARCHAR(15),
    IN p_correo VARCHAR(100),
    IN p_rol VARCHAR(20),
    IN p_clave_hash VARCHAR(255)
)
BEGIN
    INSERT INTO empleados (clave_hash, es_activo, dni, nombres, apellidos, telefono, correo, rol)
    VALUES (p_clave_hash, 1, p_dni, p_nombres, p_apellidos, p_telefono, p_correo, p_rol);
    SELECT LAST_INSERT_ID() AS id;
END //

-- ##############################################################################
-- MÓDULO 2: CATÁLOGO (CATEGORIA y PRODUCTO)
-- ##############################################################################

DROP PROCEDURE IF EXISTS sp_listar_categorias //
CREATE PROCEDURE sp_listar_categorias()
BEGIN
    SELECT id_categoria, nombre FROM categorias ORDER BY nombre;
END //

DROP PROCEDURE IF EXISTS sp_registrar_categoria //
CREATE PROCEDURE sp_registrar_categoria(
    IN p_nombre VARCHAR(60)
)
BEGIN
    INSERT INTO categorias (nombre) VALUES (p_nombre);
    SELECT LAST_INSERT_ID() AS id;
END //

DROP PROCEDURE IF EXISTS sp_actualizar_categoria //
CREATE PROCEDURE sp_actualizar_categoria(
    IN p_id_categoria INT,
    IN p_nombre VARCHAR(60)
)
BEGIN
    IF NOT EXISTS (SELECT 1 FROM categorias WHERE id_categoria = p_id_categoria) THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'La categoría seleccionada no existe.';
    END IF;
    UPDATE categorias SET nombre = p_nombre WHERE id_categoria = p_id_categoria;
END //

DROP PROCEDURE IF EXISTS sp_listar_productos //
CREATE PROCEDURE sp_listar_productos()
BEGIN
    SELECT p.id_producto, p.codigo_barras, p.nombre_producto, p.precio_producto,
           p.stock_actual, p.stock_minimo, p.categoria_id, c.nombre AS categoria
    FROM productos p
    INNER JOIN categorias c ON c.id_categoria = p.categoria_id
    ORDER BY p.nombre_producto;
END //

DROP PROCEDURE IF EXISTS sp_registrar_producto //
CREATE PROCEDURE sp_registrar_producto(
    IN p_codigo_barras VARCHAR(20),
    IN p_nombre VARCHAR(100),
    IN p_precio DECIMAL(10,2),
    IN p_stock_actual INT,
    IN p_stock_minimo INT,
    IN p_categoria_id INT
)
BEGIN
    INSERT INTO productos (codigo_barras, nombre_producto, precio_producto, stock_actual, stock_minimo, categoria_id)
    VALUES (p_codigo_barras, p_nombre, p_precio, p_stock_actual, p_stock_minimo, p_categoria_id);
    SELECT LAST_INSERT_ID() AS id;
END //

-- PRODUCTO.buscar_producto(): por parte del nombre o por código de barras exacto
DROP PROCEDURE IF EXISTS sp_buscar_producto //
CREATE PROCEDURE sp_buscar_producto(
    IN p_texto VARCHAR(100)
)
BEGIN
    SELECT p.id_producto, p.codigo_barras, p.nombre_producto, p.precio_producto,
           p.stock_actual, p.stock_minimo, p.categoria_id, c.nombre AS categoria
    FROM productos p
    INNER JOIN categorias c ON c.id_categoria = p.categoria_id
    WHERE p.nombre_producto LIKE CONCAT('%', p_texto, '%')
       OR p.codigo_barras = p_texto
    ORDER BY p.nombre_producto;
END //

-- PRODUCTO.actualizar_stock(): cantidad positiva suma, negativa resta. Nunca deja el stock negativo.
DROP PROCEDURE IF EXISTS sp_actualizar_stock_producto //
CREATE PROCEDURE sp_actualizar_stock_producto(
    IN p_id_producto INT,
    IN p_cantidad INT
)
BEGIN
    DECLARE v_stock INT;
    SELECT stock_actual INTO v_stock FROM productos WHERE id_producto = p_id_producto FOR UPDATE;
    IF v_stock IS NULL THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'El producto no existe.';
    END IF;
    IF v_stock + p_cantidad < 0 THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Stock insuficiente.';
    END IF;
    UPDATE productos SET stock_actual = stock_actual + p_cantidad WHERE id_producto = p_id_producto;
END //

-- ##############################################################################
-- MÓDULO 3: PROVEEDORES Y COMPRAS (Compra compuesta por Detalle_compra)
-- ##############################################################################

DROP PROCEDURE IF EXISTS sp_listar_proveedores //
CREATE PROCEDURE sp_listar_proveedores()
BEGIN
    SELECT id_proveedor, ruc, razon_social, telefono FROM proveedores ORDER BY razon_social;
END //

DROP PROCEDURE IF EXISTS sp_registrar_proveedor //
CREATE PROCEDURE sp_registrar_proveedor(
    IN p_ruc CHAR(11),
    IN p_razon_social VARCHAR(120),
    IN p_telefono VARCHAR(15)
)
BEGIN
    INSERT INTO proveedores (ruc, razon_social, telefono) VALUES (p_ruc, p_razon_social, p_telefono);
    SELECT LAST_INSERT_ID() AS id;
END //

DROP PROCEDURE IF EXISTS sp_listar_compras //
CREATE PROCEDURE sp_listar_compras()
BEGIN
    SELECT c.id_compra, c.numero_comprobante, c.fecha_hora, c.total_compra,
           c.proveedor_id, pr.razon_social AS proveedor, c.empleado_id
    FROM compras c
    INNER JOIN proveedores pr ON pr.id_proveedor = c.proveedor_id
    ORDER BY c.fecha_hora DESC, c.id_compra DESC
    LIMIT 20;
END //

-- Cabecera de la compra (el total se acumula con los detalles)
DROP PROCEDURE IF EXISTS sp_registrar_compra //
CREATE PROCEDURE sp_registrar_compra(
    IN p_numero_comprobante VARCHAR(20),
    IN p_proveedor_id INT,
    IN p_empleado_id INT
)
BEGIN
    INSERT INTO compras (numero_comprobante, proveedor_id, empleado_id)
    VALUES (p_numero_comprobante, p_proveedor_id, p_empleado_id);
    SELECT LAST_INSERT_ID() AS id;
END //

-- Detalle de compra: guarda la línea, SUMA el stock del producto y acumula el total
DROP PROCEDURE IF EXISTS sp_insertar_detalle_compra //
CREATE PROCEDURE sp_insertar_detalle_compra(
    IN p_compra_id INT,
    IN p_producto_id INT,
    IN p_cantidad INT,
    IN p_precio_compra_unitario DECIMAL(10,2)
)
BEGIN
    DECLARE v_subtotal DECIMAL(10,2);
    SET v_subtotal = p_cantidad * p_precio_compra_unitario;

    INSERT INTO detalle_compra (compra_id, producto_id, cantidad, precio_compra_unitario, subtotal)
    VALUES (p_compra_id, p_producto_id, p_cantidad, p_precio_compra_unitario, v_subtotal);

    UPDATE productos SET stock_actual = stock_actual + p_cantidad WHERE id_producto = p_producto_id;
    UPDATE compras SET total_compra = total_compra + v_subtotal WHERE id_compra = p_compra_id;
END //

DROP PROCEDURE IF EXISTS sp_listar_detalle_compra //
CREATE PROCEDURE sp_listar_detalle_compra(
    IN p_compra_id INT
)
BEGIN
    SELECT d.id_detalle_compra, d.producto_id, p.nombre_producto, d.cantidad,
           d.precio_compra_unitario, d.subtotal
    FROM detalle_compra d
    INNER JOIN productos p ON p.id_producto = d.producto_id
    WHERE d.compra_id = p_compra_id
    ORDER BY d.id_detalle_compra;
END //

-- ##############################################################################
-- MÓDULO 4: CLIENTES (con límite de crédito y saldo deudor)
-- ##############################################################################

DROP PROCEDURE IF EXISTS sp_listar_clientes //
CREATE PROCEDURE sp_listar_clientes()
BEGIN
    SELECT id_cliente, tipo_documento, numero_documento, nombre_completo, telefono, correo,
           estado_cliente, limite_credito, saldo_deudor
    FROM clientes ORDER BY nombre_completo;
END //

DROP PROCEDURE IF EXISTS sp_obtener_cliente //
CREATE PROCEDURE sp_obtener_cliente(
    IN p_id_cliente INT
)
BEGIN
    SELECT id_cliente, tipo_documento, numero_documento, nombre_completo, telefono, correo,
           estado_cliente, limite_credito, saldo_deudor
    FROM clientes WHERE id_cliente = p_id_cliente;
END //

DROP PROCEDURE IF EXISTS sp_registrar_cliente //
CREATE PROCEDURE sp_registrar_cliente(
    IN p_tipo_documento VARCHAR(5),
    IN p_numero_documento VARCHAR(15),
    IN p_nombre_completo VARCHAR(120),
    IN p_telefono VARCHAR(15),
    IN p_correo VARCHAR(100),
    IN p_limite_credito DECIMAL(10,2)
)
BEGIN
    IF p_limite_credito < 0 THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'El límite de crédito no puede ser negativo.';
    END IF;
    INSERT INTO clientes (tipo_documento, numero_documento, nombre_completo, telefono, correo, limite_credito)
    VALUES (p_tipo_documento, p_numero_documento, p_nombre_completo, p_telefono, p_correo, p_limite_credito);
    SELECT LAST_INSERT_ID() AS id;
END //

-- Editar el límite de crédito: no puede quedar por debajo de lo que el cliente ya debe
DROP PROCEDURE IF EXISTS sp_actualizar_limite_credito //
CREATE PROCEDURE sp_actualizar_limite_credito(
    IN p_id_cliente INT,
    IN p_limite_credito DECIMAL(10,2)
)
BEGIN
    DECLARE v_saldo DECIMAL(10,2);
    SELECT saldo_deudor INTO v_saldo FROM clientes WHERE id_cliente = p_id_cliente FOR UPDATE;
    IF v_saldo IS NULL THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'El cliente no existe.';
    END IF;
    IF p_limite_credito < v_saldo THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'El nuevo límite no puede ser menor a la deuda actual del cliente.';
    END IF;
    UPDATE clientes SET limite_credito = p_limite_credito WHERE id_cliente = p_id_cliente;
END //

-- ##############################################################################
-- MÓDULO 5: VENTAS (VENTA compuesta por DETALLE_VENTA) Y COMPROBANTE
-- ##############################################################################

DROP PROCEDURE IF EXISTS sp_listar_ventas_dia //
CREATE PROCEDURE sp_listar_ventas_dia(
    IN p_fecha DATE
)
BEGIN
    SELECT v.id_venta, v.numero_ticket, v.fecha_hora, v.total_pagar, v.condicion_pago,
           v.medio_pago, v.estado_venta, v.empleado_id, v.cliente_id,
           IFNULL(c.nombre_completo, 'Público general') AS cliente
    FROM ventas v
    LEFT JOIN clientes c ON c.id_cliente = v.cliente_id
    WHERE DATE(v.fecha_hora) = p_fecha AND v.estado_venta = 'COMPLETADA'
    ORDER BY v.fecha_hora DESC, v.id_venta DESC;
END //

-- Cabecera de venta. A crédito: el cliente es obligatorio, debe estar ACTIVO y no lleva medio de pago.
DROP PROCEDURE IF EXISTS sp_registrar_venta //
CREATE PROCEDURE sp_registrar_venta(
    IN p_numero_ticket VARCHAR(20),
    IN p_condicion_pago VARCHAR(10),
    IN p_medio_pago VARCHAR(20),
    IN p_empleado_id INT,
    IN p_cliente_id INT
)
BEGIN
    IF p_condicion_pago = 'CREDITO' THEN
        IF p_cliente_id IS NULL THEN
            SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Una venta a crédito necesita un cliente.';
        END IF;
        IF NOT EXISTS (SELECT 1 FROM clientes WHERE id_cliente = p_cliente_id AND estado_cliente = 'ACTIVO') THEN
            SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'El cliente no existe o está inactivo.';
        END IF;
    END IF;

    INSERT INTO ventas (numero_ticket, condicion_pago, medio_pago, empleado_id, cliente_id)
    VALUES (p_numero_ticket, p_condicion_pago,
            IF(p_condicion_pago = 'CREDITO', NULL, p_medio_pago),
            p_empleado_id, p_cliente_id);
    SELECT LAST_INSERT_ID() AS id;
END //

-- Detalle de venta: valida el stock, lo DESCUENTA y acumula el total de la venta
DROP PROCEDURE IF EXISTS sp_insertar_detalle_venta //
CREATE PROCEDURE sp_insertar_detalle_venta(
    IN p_venta_id INT,
    IN p_producto_id INT,
    IN p_cantidad INT,
    IN p_precio_unitario DECIMAL(10,2)
)
BEGIN
    DECLARE v_stock INT;
    DECLARE v_subtotal DECIMAL(10,2);
    SET v_subtotal = p_cantidad * p_precio_unitario;

    IF NOT EXISTS (SELECT 1 FROM ventas WHERE id_venta = p_venta_id) THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'La venta no existe.';
    END IF;

    SELECT stock_actual INTO v_stock FROM productos WHERE id_producto = p_producto_id FOR UPDATE;
    IF v_stock IS NULL THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'El producto no existe.';
    END IF;
    IF v_stock < p_cantidad THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Stock insuficiente.';
    END IF;

    INSERT INTO detalle_venta (venta_id, producto_id, cantidad, precio_unitario, subtotal)
    VALUES (p_venta_id, p_producto_id, p_cantidad, p_precio_unitario, v_subtotal);

    UPDATE productos SET stock_actual = stock_actual - p_cantidad WHERE id_producto = p_producto_id;
    UPDATE ventas SET total_pagar = total_pagar + v_subtotal WHERE id_venta = p_venta_id;
END //

-- VENTA.generar_comprobante(): tres resultados -> 1) cabecera, 2) detalle, 3) cuotas (vacío si fue al contado)
DROP PROCEDURE IF EXISTS sp_generar_comprobante_venta //
CREATE PROCEDURE sp_generar_comprobante_venta(
    IN p_venta_id INT
)
BEGIN
    SELECT v.id_venta, v.numero_ticket, v.fecha_hora, v.total_pagar, v.condicion_pago, v.medio_pago,
           v.estado_venta, v.empleado_id, v.cliente_id,
           CONCAT(e.nombres, ' ', e.apellidos) AS empleado,
           c.nombre_completo AS cliente,
           cr.id_credito, cr.monto_total, cr.saldo_pendiente, cr.numero_cuotas, cr.tasa_interes,
           cr.fecha_vencimiento, cr.estado_credito
    FROM ventas v
    INNER JOIN empleados e ON e.id_usuario = v.empleado_id
    LEFT JOIN clientes c ON c.id_cliente = v.cliente_id
    LEFT JOIN creditos cr ON cr.venta_id = v.id_venta
    WHERE v.id_venta = p_venta_id;

    SELECT d.id_detalle_venta, d.producto_id, p.nombre_producto, d.cantidad, d.precio_unitario, d.subtotal
    FROM detalle_venta d
    INNER JOIN productos p ON p.id_producto = d.producto_id
    WHERE d.venta_id = p_venta_id
    ORDER BY d.id_detalle_venta;

    SELECT q.id_cuota, q.credito_id, q.numero_cuota, q.monto_cuota, q.fecha_vencimiento, q.estado_cuota
    FROM cuotas_credito q
    INNER JOIN creditos cr ON cr.id_credito = q.credito_id
    WHERE cr.venta_id = p_venta_id
    ORDER BY q.numero_cuota;
END //

-- Reporte de ventas del día por condición y medio de pago
DROP PROCEDURE IF EXISTS sp_reporte_ventas_diarias //
CREATE PROCEDURE sp_reporte_ventas_diarias(
    IN p_fecha DATE
)
BEGIN
    SELECT condicion_pago, IFNULL(medio_pago, 'CRÉDITO') AS medio_pago,
           COUNT(*) AS cantidad_ventas, SUM(total_pagar) AS total_vendido
    FROM ventas
    WHERE DATE(fecha_hora) = p_fecha AND estado_venta = 'COMPLETADA'
    GROUP BY condicion_pago, medio_pago
    ORDER BY condicion_pago, medio_pago;
END //

-- ##############################################################################
-- MÓDULO 6: CRÉDITOS, CUOTAS Y ABONOS
-- VENTA genera Credito (1 a 0..1) / Credito tiene Cuota_Credito (1 a 1..*) /
-- Credito recibe Abono_Credito (1 a 0..*)
-- ##############################################################################

-- Crédito de una venta. Regla de negocio: saldo_deudor + monto_total <= limite_credito,
-- si no se rechaza. Al registrarse, la deuda del cliente SUBE por el monto financiado.
DROP PROCEDURE IF EXISTS sp_registrar_credito //
CREATE PROCEDURE sp_registrar_credito(
    IN p_venta_id INT,
    IN p_monto_total DECIMAL(10,2),
    IN p_numero_cuotas INT,
    IN p_tasa_interes DECIMAL(5,2),
    IN p_fecha_vencimiento DATE
)
BEGIN
    DECLARE v_condicion VARCHAR(10);
    DECLARE v_cliente INT;
    DECLARE v_limite DECIMAL(10,2);
    DECLARE v_saldo DECIMAL(10,2);

    SELECT condicion_pago, cliente_id INTO v_condicion, v_cliente FROM ventas WHERE id_venta = p_venta_id;
    IF v_condicion IS NULL THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'La venta no existe.';
    END IF;
    IF v_condicion <> 'CREDITO' THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Solo una venta a crédito genera un crédito.';
    END IF;
    IF p_numero_cuotas < 1 THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'El número de cuotas debe ser al menos 1.';
    END IF;
    IF p_fecha_vencimiento < CURDATE() THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'La fecha de vencimiento no puede ser anterior a hoy.';
    END IF;

    SELECT limite_credito, saldo_deudor INTO v_limite, v_saldo
    FROM clientes WHERE id_cliente = v_cliente FOR UPDATE;
    IF v_saldo + p_monto_total > v_limite THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Crédito insuficiente: la compra supera el límite de crédito del cliente.';
    END IF;

    INSERT INTO creditos (venta_id, monto_total, saldo_pendiente, numero_cuotas, tasa_interes, fecha_vencimiento)
    VALUES (p_venta_id, p_monto_total, p_monto_total, p_numero_cuotas, p_tasa_interes, p_fecha_vencimiento);
    SELECT LAST_INSERT_ID() AS id;

    UPDATE clientes SET saldo_deudor = saldo_deudor + p_monto_total WHERE id_cliente = v_cliente;
END //

-- Cuota del cronograma (el cronograma lo calcula Credito.calcular_cronograma() en Python)
DROP PROCEDURE IF EXISTS sp_registrar_cuota_credito //
CREATE PROCEDURE sp_registrar_cuota_credito(
    IN p_credito_id INT,
    IN p_numero_cuota INT,
    IN p_monto_cuota DECIMAL(10,2),
    IN p_fecha_vencimiento DATE
)
BEGIN
    INSERT INTO cuotas_credito (credito_id, numero_cuota, monto_cuota, fecha_vencimiento)
    VALUES (p_credito_id, p_numero_cuota, p_monto_cuota, p_fecha_vencimiento);
END //

-- Credito.actualizar_estado() en la BD: los créditos con deuda cuya fecha ya pasó quedan VENCIDO
DROP PROCEDURE IF EXISTS sp_marcar_creditos_vencidos //
CREATE PROCEDURE sp_marcar_creditos_vencidos()
BEGIN
    UPDATE creditos SET estado_credito = 'VENCIDO'
    WHERE estado_credito = 'PENDIENTE' AND saldo_pendiente > 0 AND fecha_vencimiento < CURDATE();
    SELECT ROW_COUNT() AS creditos_vencidos;
END //

-- Cuentas por cobrar: el cliente se obtiene a través de la venta (Cliente -> Venta -> Credito)
DROP PROCEDURE IF EXISTS sp_listar_creditos //
CREATE PROCEDURE sp_listar_creditos()
BEGIN
    SELECT cr.id_credito, cr.venta_id, v.numero_ticket, v.fecha_hora,
           v.total_pagar AS monto_capital, cr.monto_total, cr.saldo_pendiente, cr.numero_cuotas, cr.tasa_interes,
           cr.fecha_vencimiento, cr.estado_credito,
           cl.id_cliente, cl.nombre_completo AS cliente, cl.numero_documento
    FROM creditos cr
    INNER JOIN ventas v ON v.id_venta = cr.venta_id
    INNER JOIN clientes cl ON cl.id_cliente = v.cliente_id
    ORDER BY FIELD(cr.estado_credito, 'VENCIDO', 'PENDIENTE', 'PAGADO'), cr.fecha_vencimiento, cr.id_credito;
END //

DROP PROCEDURE IF EXISTS sp_listar_cuotas_credito //
CREATE PROCEDURE sp_listar_cuotas_credito(
    IN p_credito_id INT
)
BEGIN
    SELECT id_cuota, credito_id, numero_cuota, monto_cuota, fecha_vencimiento, estado_cuota
    FROM cuotas_credito
    WHERE credito_id = p_credito_id
    ORDER BY numero_cuota;
END //

DROP PROCEDURE IF EXISTS sp_listar_abonos_credito //
CREATE PROCEDURE sp_listar_abonos_credito(
    IN p_credito_id INT
)
BEGIN
    SELECT a.id_abono, a.credito_id, a.empleado_id, a.fecha_abono, a.monto_abonado, a.medio_pago,
           CONCAT(e.nombres, ' ', e.apellidos) AS empleado
    FROM abonos_credito a
    INNER JOIN empleados e ON e.id_usuario = a.empleado_id
    WHERE a.credito_id = p_credito_id
    ORDER BY a.fecha_abono, a.id_abono;
END //

-- Registrar abono: rechaza abonos mayores a la deuda; baja el saldo del crédito y la deuda del
-- cliente; marca como PAGADA cada cuota que el total abonado ya cubre; si no queda deuda, PAGADO.
DROP PROCEDURE IF EXISTS sp_registrar_abono_credito //
CREATE PROCEDURE sp_registrar_abono_credito(
    IN p_credito_id INT,
    IN p_empleado_id INT,
    IN p_monto_abonado DECIMAL(10,2),
    IN p_medio_pago VARCHAR(20)
)
BEGIN
    DECLARE v_saldo DECIMAL(10,2);
    DECLARE v_monto_total DECIMAL(10,2);
    DECLARE v_cliente INT;
    DECLARE v_pagado DECIMAL(10,2);

    SELECT cr.saldo_pendiente, cr.monto_total, v.cliente_id INTO v_saldo, v_monto_total, v_cliente
    FROM creditos cr INNER JOIN ventas v ON v.id_venta = cr.venta_id
    WHERE cr.id_credito = p_credito_id FOR UPDATE;

    IF v_saldo IS NULL THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'El crédito no existe.';
    END IF;
    IF v_saldo = 0 THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'El crédito ya está pagado.';
    END IF;
    IF p_monto_abonado > v_saldo THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'El abono supera el saldo pendiente.';
    END IF;

    INSERT INTO abonos_credito (credito_id, empleado_id, monto_abonado, medio_pago)
    VALUES (p_credito_id, p_empleado_id, p_monto_abonado, p_medio_pago);

    UPDATE creditos SET saldo_pendiente = saldo_pendiente - p_monto_abonado WHERE id_credito = p_credito_id;
    UPDATE clientes SET saldo_deudor = GREATEST(saldo_deudor - p_monto_abonado, 0) WHERE id_cliente = v_cliente;

    -- Cuotas: se pagan en orden; una cuota queda PAGADA cuando lo abonado cubre su monto acumulado
    SET v_pagado = v_monto_total - (v_saldo - p_monto_abonado);
    UPDATE cuotas_credito q
    INNER JOIN (SELECT id_cuota, SUM(monto_cuota) OVER (ORDER BY numero_cuota) AS acumulado
                FROM cuotas_credito WHERE credito_id = p_credito_id) x ON x.id_cuota = q.id_cuota
    SET q.estado_cuota = IF(x.acumulado <= v_pagado, 'PAGADA', 'PENDIENTE');

    UPDATE creditos SET estado_credito = 'PAGADO'
    WHERE id_credito = p_credito_id AND saldo_pendiente = 0;
END //

DELIMITER ;

-- ==============================================================================
-- DATOS SEMILLA DE PRUEBA (SEEDERS)
-- ==============================================================================
-- Empleados. Las claves se guardan con BCrypt (factor de costo 12):
--   administrador -> DNI 12345678, contraseña admin123
--   cajero        -> DNI 87654321, contraseña caja123
INSERT INTO empleados (id_usuario, clave_hash, dni, nombres, apellidos, telefono, correo, rol) VALUES
(1, '$2b$12$qbZinTP74MLwxx1n11Q9veUyn2cLaC1Dzx62lNKAkTn.hpGe6Z2iq', '12345678', 'Alejandro', 'Rioja Santisteban', '999111222', 'admin@bodegadt.pe', 'ADMINISTRADOR'),
(2, '$2b$12$EvXydUod2LYbZfIVqcAmKO7LvIROuykBArYG0/fVv/Je6YCGi22pe', '87654321', 'Rosa', 'Pérez Díaz', '999333444', 'rosa@bodegadt.pe', 'CAJERO');

-- Catálogo
INSERT INTO categorias (id_categoria, nombre) VALUES
(1, 'Abarrotes'), (2, 'Lácteos'), (3, 'Bebidas'), (4, 'Limpieza');

INSERT INTO productos (id_producto, codigo_barras, nombre_producto, precio_producto, stock_actual, stock_minimo, categoria_id) VALUES
(1, '7751234000011', 'Arroz Costeño 1 kg', 4.50, 40, 10, 1),
(2, '7751234000028', 'Aceite Primor 1 L', 9.80, 25, 8, 1),
(3, '7751234000035', 'Leche Gloria 400 g', 4.20, 30, 12, 2),
(4, '7751234000042', 'Gaseosa Inca Kola 1.5 L', 7.50, 20, 6, 3),
(5, '7751234000059', 'Detergente Bolívar 800 g', 11.00, 5, 6, 4);

-- Proveedor
INSERT INTO proveedores (id_proveedor, ruc, razon_social, telefono) VALUES
(1, '20123456789', 'Distribuidora Norte S.A.C.', '074222333');

-- Clientes: María tiene S/ 200 de límite; Pedro no tiene crédito (límite 0: solo compra al contado)
INSERT INTO clientes (id_cliente, tipo_documento, numero_documento, nombre_completo, telefono, limite_credito, saldo_deudor) VALUES
(1, 'DNI', '45678912', 'María López Torres', '988777666', 200.00, 0.00),
(2, 'DNI', '41234567', 'Pedro Gil Ramos', '977666555', 0.00, 0.00);
