DROP DATABASE IF EXISTS bd_bodega;
CREATE DATABASE bd_bodega CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE bd_bodega;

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
