-- ==============================================================================
-- PROCEDIMIENTOS_BODEGA.SQL  —  Bodega D&T: Sistema de Gestión Comercial y Control de Abastecimiento
-- Script ÚNICO: crea la base de datos, sus tablas, todos los procedimientos y los datos de prueba.
-- Se ejecuta una sola vez y completo en MySQL Workbench (botón del rayo).
--
--   [Semana 18]  Base de datos bd_bodega (tablas, relaciones, restricciones) y SPs base del equipo
--   [Semana 19]  SP de login por DNI + usuarios semilla con clave BCrypt
--   [Semana 20]  Listar / buscar (Top 20)                       — 5 tablas
--   [Semana 21]  Registrar en transacción con OUT p_id_generado — 5 tablas
--   [Semana 22]  Obtener por id + actualizar (ACID)             — 5 tablas
--   [Semana 23]  Eliminar: lógico o físico (error 1451)         — 5 tablas
--   [Semana 25]  Reportes con filtros multinivel                — 5 tablas
--   [Semana 27]  Tableros: Inventario, Empleados, Proveedores, Clientes
--   [Semana 29]  Usuario administrador personal (opcional)
--   (Semanas 26, 29 y 30 son de la interfaz en Python: no necesitan SQL nuevo, salvo el usuario de la S29)
-- ==============================================================================


-- ##############################################################################
-- [Semana 18] BASE DE DATOS: TABLAS Y RELACIONES
-- ##############################################################################

DROP DATABASE IF EXISTS bd_bodega;
CREATE DATABASE bd_bodega CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE bd_bodega;
SET NAMES utf8mb4;

-- ==============================================================================
-- BASE DE DATOS DE LA BODEGA D&T  (alineada al diagrama de clases corregido)
--
-- No toda clase del diagrama es una tabla. Solo lo es la clase donde se GUARDA
-- información cuando una pantalla registra algo (un empleado, un cliente, una venta...).
--
--   CLASE DEL DIAGRAMA       ->  EN LA BASE DE DATOS
--   ------------------------------------------------------------------------------
--   USUARIO (padre abstracto) ->  NO es tabla: sus atributos (clave, es_activo) son
--                                 columnas de EMPLEADOS (herencia colapsada)
--   EMPLEADO                  ->  tabla EMPLEADOS (la columna "rol" indica ADMINISTRADOR,
--                                 CAJERO o ALMACENERO)
--   PROVEEDOR                 ->  tabla PROVEEDORES
--   CATEGORIA                 ->  tabla CATEGORIAS
--   PRODUCTO                  ->  tabla PRODUCTOS
--   Compra / Detalle_compra   ->  tablas COMPRAS / DETALLE_COMPRA   (composición)
--   CLIENTE                   ->  tabla CLIENTES (con su límite de crédito y su saldo deudor)
--   VENTA / DETALLE_VENTA     ->  tablas VENTAS / DETALLE_VENTA     (composición)
--   Credito                   ->  tabla CREDITOS (lo GENERA una venta a crédito: 1 a 0..1)
--   Cuota_Credito             ->  tabla CUOTAS_CREDITO (composición del crédito)
--   Abono_Credito             ->  tabla ABONOS_CREDITO
--
-- El cliente de un crédito se obtiene a través de su venta (Cliente -> Venta -> Credito),
-- por eso CREDITOS no tiene columna cliente_id: así se evita la relación circular.
--
-- Las contraseñas se guardan con BCrypt: la columna empleados.clave_hash guarda el hash.
-- Los métodos del diagrama (iniciar_sesion, buscar_producto, procesar_venta,
-- verificar_disponibilidad, calcular_cronograma...) NO son tablas: son lógica en Python
-- (entidades y controladores) y procedimientos almacenados de procedimientos.sql.
-- ==============================================================================

-- ==============================================================================
-- 1. MÓDULO DE SEGURIDAD Y PERSONAL (USUARIO + EMPLEADO)
-- ==============================================================================
CREATE TABLE empleados (
    id_usuario INT AUTO_INCREMENT PRIMARY KEY,           -- USUARIO.id_usuario
    clave_hash VARCHAR(255) NOT NULL,                    -- USUARIO.clave: hash BCrypt (60 caracteres), nunca la clave en texto plano
    es_activo TINYINT(1) NOT NULL DEFAULT 1,             -- USUARIO.es_activo
    dni CHAR(8) NOT NULL UNIQUE,
    nombres VARCHAR(80) NOT NULL,
    apellidos VARCHAR(80) NOT NULL,
    telefono VARCHAR(15) NULL,
    correo VARCHAR(100) NULL UNIQUE,
    rol ENUM('ADMINISTRADOR', 'CAJERO', 'ALMACENERO') NOT NULL DEFAULT 'CAJERO'
) ENGINE=InnoDB;

-- ==============================================================================
-- 2. MÓDULO DE CATÁLOGO (CATEGORIA agrupa PRODUCTO)
-- ==============================================================================
CREATE TABLE categorias (
    id_categoria INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(60) NOT NULL UNIQUE
) ENGINE=InnoDB;

CREATE TABLE productos (
    id_producto INT AUTO_INCREMENT PRIMARY KEY,
    codigo_barras VARCHAR(20) NULL UNIQUE,
    nombre_producto VARCHAR(100) NOT NULL,
    precio_producto DECIMAL(10,2) NOT NULL,
    stock_actual INT NOT NULL DEFAULT 0,
    stock_minimo INT NOT NULL DEFAULT 0,
    categoria_id INT NOT NULL,
    CONSTRAINT ck_producto_precio CHECK (precio_producto >= 0),
    CONSTRAINT ck_producto_stock CHECK (stock_actual >= 0 AND stock_minimo >= 0),
    CONSTRAINT fk_producto_categoria FOREIGN KEY (categoria_id)
        REFERENCES categorias(id_categoria) ON DELETE RESTRICT ON UPDATE CASCADE,
    INDEX idx_producto_nombre (nombre_producto)
) ENGINE=InnoDB;

-- ==============================================================================
-- 3. MÓDULO DE PROVEEDORES Y COMPRAS (PROVEEDOR suministra Compra; Compra compuesta por Detalle_compra)
-- ==============================================================================
CREATE TABLE proveedores (
    id_proveedor INT AUTO_INCREMENT PRIMARY KEY,
    ruc CHAR(11) NOT NULL UNIQUE,
    razon_social VARCHAR(120) NOT NULL,
    telefono VARCHAR(15) NULL
) ENGINE=InnoDB;

CREATE TABLE compras (
    id_compra INT AUTO_INCREMENT PRIMARY KEY,
    numero_comprobante VARCHAR(20) NOT NULL,
    fecha_hora DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    total_compra DECIMAL(10,2) NOT NULL DEFAULT 0,
    proveedor_id INT NOT NULL,                           -- PROVEEDOR suministra (1 a 0..*)
    empleado_id INT NOT NULL,                            -- EMPLEADO registra (1 a 0..*)
    CONSTRAINT uk_compra_comprobante UNIQUE (proveedor_id, numero_comprobante),
    CONSTRAINT fk_compra_proveedor FOREIGN KEY (proveedor_id)
        REFERENCES proveedores(id_proveedor) ON DELETE RESTRICT ON UPDATE CASCADE,
    CONSTRAINT fk_compra_empleado FOREIGN KEY (empleado_id)
        REFERENCES empleados(id_usuario) ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB;

CREATE TABLE detalle_compra (
    id_detalle_compra INT AUTO_INCREMENT PRIMARY KEY,
    compra_id INT NOT NULL,                              -- composición: si se borra la compra, se borran sus detalles
    producto_id INT NOT NULL,                            -- incluido en PRODUCTO
    cantidad INT NOT NULL,
    precio_compra_unitario DECIMAL(10,2) NOT NULL,
    subtotal DECIMAL(10,2) NOT NULL,
    CONSTRAINT ck_dcompra_cantidad CHECK (cantidad > 0),
    CONSTRAINT ck_dcompra_precio CHECK (precio_compra_unitario >= 0),
    CONSTRAINT fk_dcompra_compra FOREIGN KEY (compra_id)
        REFERENCES compras(id_compra) ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT fk_dcompra_producto FOREIGN KEY (producto_id)
        REFERENCES productos(id_producto) ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB;

-- ==============================================================================
-- 4. MÓDULO DE CLIENTES
-- Regla de negocio: cada cliente tiene un LÍMITE de crédito y un SALDO DEUDOR
-- (deuda acumulada). Una venta a crédito se rechaza si saldo_deudor + compra > límite.
-- ==============================================================================
CREATE TABLE clientes (
    id_cliente INT AUTO_INCREMENT PRIMARY KEY,
    tipo_documento ENUM('DNI', 'RUC', 'CE') NOT NULL DEFAULT 'DNI',
    numero_documento VARCHAR(15) NOT NULL,
    nombre_completo VARCHAR(120) NOT NULL,
    telefono VARCHAR(15) NULL,
    correo VARCHAR(100) NULL,
    estado_cliente ENUM('ACTIVO', 'INACTIVO') NOT NULL DEFAULT 'ACTIVO',
    limite_credito DECIMAL(10,2) NOT NULL DEFAULT 0.00,  -- límite máximo de crédito asignado
    saldo_deudor DECIMAL(10,2) NOT NULL DEFAULT 0.00,    -- deuda acumulada actual del cliente
    CONSTRAINT uk_cliente_documento UNIQUE (tipo_documento, numero_documento),
    CONSTRAINT ck_cliente_credito CHECK (limite_credito >= 0 AND saldo_deudor >= 0)
) ENGINE=InnoDB;

-- ==============================================================================
-- 5. MÓDULO DE VENTAS (CLIENTE realiza VENTA; EMPLEADO atiende VENTA;
--    VENTA compuesta por DETALLE_VENTA)
-- Toda venta genera su comprobante; condicion_pago dice si fue AL CONTADO o A CRÉDITO.
-- ==============================================================================
CREATE TABLE ventas (
    id_venta INT AUTO_INCREMENT PRIMARY KEY,
    numero_ticket VARCHAR(20) NOT NULL UNIQUE,
    fecha_hora DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    total_pagar DECIMAL(10,2) NOT NULL DEFAULT 0,
    condicion_pago ENUM('CONTADO', 'CREDITO') NOT NULL DEFAULT 'CONTADO',
    medio_pago ENUM('EFECTIVO', 'YAPE', 'PLIN', 'TRANSFERENCIA') NULL,   -- solo en ventas al contado
    estado_venta ENUM('COMPLETADA', 'ANULADA') NOT NULL DEFAULT 'COMPLETADA',
    empleado_id INT NOT NULL,                            -- EMPLEADO atiende (1 a 0..*)
    cliente_id INT NULL,                                 -- CLIENTE realiza (0..1 a 0..*): al contado puede ser público general
    CONSTRAINT ck_venta_pago CHECK (
        (condicion_pago = 'CONTADO' AND medio_pago IS NOT NULL)
        OR (condicion_pago = 'CREDITO' AND cliente_id IS NOT NULL AND medio_pago IS NULL)
    ),
    CONSTRAINT fk_venta_empleado FOREIGN KEY (empleado_id)
        REFERENCES empleados(id_usuario) ON DELETE RESTRICT ON UPDATE CASCADE,
    -- Sin ON UPDATE CASCADE: MySQL no permite usar en un CHECK una columna con acción referencial.
    CONSTRAINT fk_venta_cliente FOREIGN KEY (cliente_id)
        REFERENCES clientes(id_cliente) ON DELETE RESTRICT ON UPDATE RESTRICT,
    INDEX idx_venta_fecha (fecha_hora)
) ENGINE=InnoDB;

CREATE TABLE detalle_venta (
    id_detalle_venta INT AUTO_INCREMENT PRIMARY KEY,
    venta_id INT NOT NULL,                               -- composición
    producto_id INT NOT NULL,                            -- incluido en PRODUCTO
    cantidad INT NOT NULL,
    precio_unitario DECIMAL(10,2) NOT NULL,
    subtotal DECIMAL(10,2) NOT NULL,
    CONSTRAINT ck_dventa_cantidad CHECK (cantidad > 0),
    CONSTRAINT fk_dventa_venta FOREIGN KEY (venta_id)
        REFERENCES ventas(id_venta) ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT fk_dventa_producto FOREIGN KEY (producto_id)
        REFERENCES productos(id_producto) ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB;

-- ==============================================================================
-- 6. MÓDULO DE CRÉDITOS (VENTA genera Credito; Credito tiene Cuota_Credito;
--    Credito recibe Abono_Credito; EMPLEADO registra Abono_Credito)
-- ==============================================================================
CREATE TABLE creditos (
    id_credito INT AUTO_INCREMENT PRIMARY KEY,
    venta_id INT NOT NULL UNIQUE,                        -- genera (1 a 0..1): una venta genera como máximo un crédito
    monto_total DECIMAL(10,2) NOT NULL,                  -- monto financiado (total de la venta + interés)
    saldo_pendiente DECIMAL(10,2) NOT NULL,              -- lo que falta pagar de este crédito
    numero_cuotas INT NOT NULL DEFAULT 1,
    tasa_interes DECIMAL(5,2) NOT NULL DEFAULT 0.00,     -- % de interés (la bodega trabaja con 0.00 %)
    fecha_vencimiento DATE NOT NULL,                     -- fecha límite para el pago final
    estado_credito ENUM('PENDIENTE', 'PAGADO', 'VENCIDO') NOT NULL DEFAULT 'PENDIENTE',
    CONSTRAINT ck_credito_valores CHECK (monto_total > 0 AND saldo_pendiente >= 0
                                         AND saldo_pendiente <= monto_total),
    CONSTRAINT ck_credito_cuotas CHECK (numero_cuotas >= 1),
    CONSTRAINT ck_credito_tasa CHECK (tasa_interes >= 0),
    CONSTRAINT fk_credito_venta FOREIGN KEY (venta_id)
        REFERENCES ventas(id_venta) ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB;

CREATE TABLE cuotas_credito (
    id_cuota INT AUTO_INCREMENT PRIMARY KEY,
    credito_id INT NOT NULL,                             -- composición: las cuotas no existen sin su crédito
    numero_cuota INT NOT NULL,                           -- número correlativo de la cuota
    monto_cuota DECIMAL(10,2) NOT NULL,
    fecha_vencimiento DATE NOT NULL,                     -- fecha límite de la cuota
    estado_cuota ENUM('PENDIENTE', 'PAGADA') NOT NULL DEFAULT 'PENDIENTE',
    CONSTRAINT uk_cuota_numero UNIQUE (credito_id, numero_cuota),
    CONSTRAINT ck_cuota_monto CHECK (monto_cuota > 0),
    CONSTRAINT fk_cuota_credito FOREIGN KEY (credito_id)
        REFERENCES creditos(id_credito) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB;

CREATE TABLE abonos_credito (
    id_abono INT AUTO_INCREMENT PRIMARY KEY,
    credito_id INT NOT NULL,                             -- Credito recibe (1 a 0..*)
    empleado_id INT NOT NULL,                            -- EMPLEADO registra (1 a 0..*)
    fecha_abono DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    monto_abonado DECIMAL(10,2) NOT NULL,
    medio_pago ENUM('EFECTIVO', 'YAPE', 'PLIN', 'TRANSFERENCIA') NOT NULL DEFAULT 'EFECTIVO',
    CONSTRAINT ck_abono_monto CHECK (monto_abonado > 0),
    CONSTRAINT fk_abono_credito FOREIGN KEY (credito_id)
        REFERENCES creditos(id_credito) ON DELETE RESTRICT ON UPDATE CASCADE,
    CONSTRAINT fk_abono_empleado FOREIGN KEY (empleado_id)
        REFERENCES empleados(id_usuario) ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB;

-- ##############################################################################
-- [Semana 18 y 19] PROCEDIMIENTOS BASE DEL EQUIPO, LOGIN Y DATOS DE PRUEBA
-- ##############################################################################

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
-- [Semana 19] Login: lo usa AuthController para validar el DNI y comparar la clave con BCrypt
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

-- [Semana 18] SP base del equipo (bd_bodega original)
DROP PROCEDURE IF EXISTS sp_listar_empleados //
CREATE PROCEDURE sp_listar_empleados()
BEGIN
    SELECT id_usuario, dni, nombres, apellidos, telefono, correo, rol, es_activo
    FROM empleados
    ORDER BY apellidos, nombres;
END //

-- SP: Registrar empleado. Recibe la clave YA ENCRIPTADA (hash BCrypt), nunca la clave en texto plano.
-- [Semana 18] SP base del equipo (bd_bodega original)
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

-- [Semana 18] SP base del equipo (bd_bodega original)
DROP PROCEDURE IF EXISTS sp_listar_categorias //
CREATE PROCEDURE sp_listar_categorias()
BEGIN
    SELECT id_categoria, nombre FROM categorias ORDER BY nombre;
END //

-- [Semana 18] SP base del equipo (bd_bodega original)
DROP PROCEDURE IF EXISTS sp_registrar_categoria //
CREATE PROCEDURE sp_registrar_categoria(
    IN p_nombre VARCHAR(60)
)
BEGIN
    INSERT INTO categorias (nombre) VALUES (p_nombre);
    SELECT LAST_INSERT_ID() AS id;
END //

-- [Semana 18] SP base del equipo (bd_bodega original)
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

-- [Semana 18] SP base del equipo (bd_bodega original)
DROP PROCEDURE IF EXISTS sp_listar_productos //
CREATE PROCEDURE sp_listar_productos()
BEGIN
    SELECT p.id_producto, p.codigo_barras, p.nombre_producto, p.precio_producto,
           p.stock_actual, p.stock_minimo, p.categoria_id, c.nombre AS categoria
    FROM productos p
    INNER JOIN categorias c ON c.id_categoria = p.categoria_id
    ORDER BY p.nombre_producto;
END //

-- [Semana 18] SP base del equipo (bd_bodega original)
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
-- [Semana 18] SP base del equipo (bd_bodega original)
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
-- [Semana 18] SP base del equipo (bd_bodega original)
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

-- [Semana 18] SP base del equipo (bd_bodega original)
DROP PROCEDURE IF EXISTS sp_listar_proveedores //
CREATE PROCEDURE sp_listar_proveedores()
BEGIN
    SELECT id_proveedor, ruc, razon_social, telefono FROM proveedores ORDER BY razon_social;
END //

-- [Semana 18] SP base del equipo (bd_bodega original)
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

-- [Semana 18] SP base del equipo (bd_bodega original)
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
-- [Semana 18] SP base del equipo (bd_bodega original)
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
-- [Semana 18] SP base del equipo (bd_bodega original)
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

-- [Semana 18] SP base del equipo (bd_bodega original)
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

-- [Semana 18] SP base del equipo (bd_bodega original)
DROP PROCEDURE IF EXISTS sp_listar_clientes //
CREATE PROCEDURE sp_listar_clientes()
BEGIN
    SELECT id_cliente, tipo_documento, numero_documento, nombre_completo, telefono, correo,
           estado_cliente, limite_credito, saldo_deudor
    FROM clientes ORDER BY nombre_completo;
END //

-- [Semana 18] SP base del equipo (bd_bodega original)
DROP PROCEDURE IF EXISTS sp_obtener_cliente //
CREATE PROCEDURE sp_obtener_cliente(
    IN p_id_cliente INT
)
BEGIN
    SELECT id_cliente, tipo_documento, numero_documento, nombre_completo, telefono, correo,
           estado_cliente, limite_credito, saldo_deudor
    FROM clientes WHERE id_cliente = p_id_cliente;
END //

-- [Semana 18] SP base del equipo (bd_bodega original)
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
-- [Semana 18] SP base del equipo (bd_bodega original)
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

-- [Módulo 5 - pendiente] SP base del equipo; lo usará el módulo de Ventas/Créditos cuando se implemente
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
-- [Módulo 5 - pendiente] SP base del equipo; lo usará el módulo de Ventas/Créditos cuando se implemente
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
-- [Módulo 5 - pendiente] SP base del equipo; lo usará el módulo de Ventas/Créditos cuando se implemente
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
-- [Módulo 5 - pendiente] SP base del equipo; lo usará el módulo de Ventas/Créditos cuando se implemente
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
-- [Módulo 5 - pendiente] SP base del equipo; lo usará el módulo de Ventas/Créditos cuando se implemente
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
-- [Módulo 5 - pendiente] SP base del equipo; lo usará el módulo de Ventas/Créditos cuando se implemente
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
-- [Módulo 5 - pendiente] SP base del equipo; lo usará el módulo de Ventas/Créditos cuando se implemente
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
-- [Módulo 5 - pendiente] SP base del equipo; lo usará el módulo de Ventas/Créditos cuando se implemente
DROP PROCEDURE IF EXISTS sp_marcar_creditos_vencidos //
CREATE PROCEDURE sp_marcar_creditos_vencidos()
BEGIN
    UPDATE creditos SET estado_credito = 'VENCIDO'
    WHERE estado_credito = 'PENDIENTE' AND saldo_pendiente > 0 AND fecha_vencimiento < CURDATE();
    SELECT ROW_COUNT() AS creditos_vencidos;
END //

-- Cuentas por cobrar: el cliente se obtiene a través de la venta (Cliente -> Venta -> Credito)
-- [Módulo 5 - pendiente] SP base del equipo; lo usará el módulo de Ventas/Créditos cuando se implemente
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

-- [Módulo 5 - pendiente] SP base del equipo; lo usará el módulo de Ventas/Créditos cuando se implemente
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

-- [Módulo 5 - pendiente] SP base del equipo; lo usará el módulo de Ventas/Créditos cuando se implemente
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
-- [Módulo 5 - pendiente] SP base del equipo; lo usará el módulo de Ventas/Créditos cuando se implemente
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
-- [Semana 19] DATOS SEMILLA DE PRUEBA (SEEDERS): usuarios con clave BCrypt para el login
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

-- ##############################################################################
-- [Semanas 20 a 23] MANTENIMIENTO (CRUD) DE LAS 5 TABLAS
-- ##############################################################################

-- ==============================================================================
-- BODEGA D&T — PROCEDIMIENTOS S20 a S23 (modelo rioja-biblioteca)
-- NO borra ni modifica tablas ni datos: se ejecuta DESPUÉS de bd_bodega.sql y
-- procedimientos.sql del equipo, sobre la base existente.
--   [Semana 20] listar / buscar (Top 20)
--   [Semana 21] registrar en transacción con parámetro OUT p_id_generado
--   [Semana 22] obtener por id + actualizar en transacción (ACID)
--   [Semana 23] eliminar: lógico (desactivar) o físico (falla con 1451 si tiene historial)
-- ==============================================================================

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

-- ##############################################################################
-- [Semana 25] REPORTES CON FILTROS MULTINIVEL
-- ##############################################################################

-- ==============================================================================
-- [Semana 25] PROCEDIMIENTOS DE REPORTE CON FILTROS MULTINIVEL (uno por integrante)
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

-- ##############################################################################
-- [Semana 27] TABLEROS (DASHBOARDS)
-- ##############################################################################

-- ##############################################################################
-- [Semana 27] TABLERO GERENCIAL DE INVENTARIO (Dashboard) — Módulo 2 (Rioja + Soto)
-- MySQL hace el cálculo en el servidor con funciones de agregación (COUNT y SUM).
-- IFNULL(..., 0): si un filtro no encuentra registros devuelve 0 y no NULL.
-- ##############################################################################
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
-- [Semana 27] TABLEROS DE TEJEDA (empleados), NEYRA (proveedores) y CAICAY (clientes)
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

-- [Semana 27] Tablero Gerencial de Proveedores (Neyra): 1 sola fila con los totales
DROP PROCEDURE IF EXISTS sp_dashboard_estadisticas_proveedores $$
CREATE PROCEDURE sp_dashboard_estadisticas_proveedores(
    IN p_tipo VARCHAR(20),         -- 'TODOS', 'EMPRESA' o 'PERSONA NATURAL'
    IN p_telefono VARCHAR(20),     -- 'TODOS', 'CON TELÉFONO' o 'SIN TELÉFONO'
    IN p_solo_con_compras INT      -- 1 = solo los que ya nos vendieron
)
BEGIN
    SELECT
        COUNT(pr.id_proveedor) AS total_proveedores,
        IFNULL(SUM(CASE WHEN EXISTS (SELECT 1 FROM compras c WHERE c.proveedor_id = pr.id_proveedor) THEN 1 ELSE 0 END), 0) AS total_con_compras,
        IFNULL(SUM(CASE WHEN NOT EXISTS (SELECT 1 FROM compras c WHERE c.proveedor_id = pr.id_proveedor) THEN 1 ELSE 0 END), 0) AS total_sin_compras,
        IFNULL(SUM(CASE WHEN LEFT(pr.ruc, 2) = '20' THEN 1 ELSE 0 END), 0) AS tipo_empresa,
        IFNULL(SUM(CASE WHEN LEFT(pr.ruc, 2) = '10' THEN 1 ELSE 0 END), 0) AS tipo_persona
    FROM proveedores pr
    WHERE (p_tipo = 'TODOS'
           OR (p_tipo = 'EMPRESA' AND LEFT(pr.ruc, 2) = '20')
           OR (p_tipo = 'PERSONA NATURAL' AND LEFT(pr.ruc, 2) = '10'))
      AND (p_telefono = 'TODOS'
           OR (p_telefono = 'CON TELÉFONO' AND pr.telefono IS NOT NULL)
           OR (p_telefono = 'SIN TELÉFONO' AND pr.telefono IS NULL))
      AND (p_solo_con_compras = 0
           OR EXISTS (SELECT 1 FROM compras c WHERE c.proveedor_id = pr.id_proveedor));
END $$

-- [Semana 27] Tablero Gerencial de Clientes (Caicay): 1 sola fila con los totales
DROP PROCEDURE IF EXISTS sp_dashboard_estadisticas_clientes $$
CREATE PROCEDURE sp_dashboard_estadisticas_clientes(
    IN p_tipo_documento VARCHAR(5),  -- 'TODOS', 'DNI', 'RUC' o 'CE'
    IN p_solo_activos INT,           -- 1 = solo ACTIVO
    IN p_solo_con_deuda INT          -- 1 = solo saldo_deudor > 0
)
BEGIN
    SELECT
        COUNT(id_cliente) AS total_clientes,
        IFNULL(SUM(CASE WHEN estado_cliente = 'ACTIVO' THEN 1 ELSE 0 END), 0) AS total_activos,
        IFNULL(SUM(CASE WHEN estado_cliente = 'INACTIVO' THEN 1 ELSE 0 END), 0) AS total_inactivos,
        IFNULL(SUM(saldo_deudor), 0) AS deuda_total,
        IFNULL(SUM(CASE WHEN tipo_documento = 'DNI' THEN 1 ELSE 0 END), 0) AS tipo_dni,
        IFNULL(SUM(CASE WHEN tipo_documento = 'RUC' THEN 1 ELSE 0 END), 0) AS tipo_ruc,
        IFNULL(SUM(CASE WHEN tipo_documento = 'CE' THEN 1 ELSE 0 END), 0) AS tipo_ce
    FROM clientes
    WHERE (p_tipo_documento = 'TODOS' OR tipo_documento = p_tipo_documento)
      AND (p_solo_activos = 0 OR estado_cliente = 'ACTIVO')
      AND (p_solo_con_deuda = 0 OR saldo_deudor > 0);
END $$

DELIMITER ;

-- ##############################################################################
-- [Semana 29] USUARIO ADMINISTRADOR PERSONAL (OPCIONAL)
-- ##############################################################################

-- [Semana 29] Usuario administrador personal (opcional). Ejecutar DESPUÉS de 01..05.
-- Login: DNI 60884341 / contraseña admin123 (se guarda como hash BCrypt, rounds=12)

INSERT INTO empleados (clave_hash, es_activo, dni, nombres, apellidos, rol)
VALUES ('$2b$12$IRCxWK5p54uqyVXorhYRJ.BGoArL5Rk89uJkD/WS3F76CfDDc.WXG', 1,
        '60884341', 'Alejandro', 'Rioja', 'ADMINISTRADOR')
ON DUPLICATE KEY UPDATE clave_hash = VALUES(clave_hash), es_activo = 1, rol = 'ADMINISTRADOR';
