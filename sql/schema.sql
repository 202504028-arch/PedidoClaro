-- PedidoClaro: estructura de la base de datos
-- Uso: mariadb -u PedidoClaro_user -p PedidoClaro < sql/schema.sql

CREATE TABLE IF NOT EXISTS clienta (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    telefono VARCHAR(20),
    notas TEXT,
    creada_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE producto (
    id INT AUTO_INCREMENT PRIMARY KEY,
    codigo VARCHAR(30) NULL,
    color VARCHAR(40) NULL,
    nombre VARCHAR(100) NULL,
    marca VARCHAR(50) NOT NULL,
    categoria VARCHAR(50) NULL,
    publico VARCHAR(20) NULL,
    temporada VARCHAR(30) NULL,
    precio DECIMAL(10,2) NOT NULL,
    pagina_catalogo VARCHAR(20) NULL,
    activo TINYINT(1) NOT NULL DEFAULT 1,
    CONSTRAINT chk_producto_precio CHECK (precio > 0),
    INDEX idx_producto_codigo (codigo)
);

CREATE TABLE IF NOT EXISTS pedido (
    id INT AUTO_INCREMENT PRIMARY KEY,
    clienta_id INT NOT NULL,
    fecha_pedido DATE NOT NULL,
    fecha_entrega DATE,
    entregado BOOLEAN NOT NULL DEFAULT 0,
    notas TEXT,
    FOREIGN KEY (clienta_id) REFERENCES clienta(id)
);

CREATE TABLE detalle_pedido (
  id INT AUTO_INCREMENT PRIMARY KEY,
  pedido_id INT NOT NULL,
  producto_id INT NOT NULL,
  talla VARCHAR(10),
  cantidad INT NOT NULL,
  precio_unitario DECIMAL(10,2) NOT NULL,
  CONSTRAINT chk_detalle_cantidad CHECK (cantidad > 0),
  CONSTRAINT chk_detalle_precio CHECK (precio_unitario > 0),
  CONSTRAINT fk_detalle_pedido_pedido
    FOREIGN KEY (pedido_id) REFERENCES pedido(id) ON DELETE CASCADE,
  FOREIGN KEY (producto_id) REFERENCES producto(id)
);

CREATE TABLE IF NOT EXISTS abono (
    id INT AUTO_INCREMENT PRIMARY KEY,
    clienta_id INT NOT NULL,
    monto DECIMAL(10,2) NOT NULL CHECK (monto > 0),
    fecha DATE NOT NULL,
    descripcion VARCHAR(200),
    FOREIGN KEY (clienta_id) REFERENCES clienta(id)
);