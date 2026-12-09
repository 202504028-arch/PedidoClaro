-- PedidoClaro: estructura de la base de datos
-- Uso: mariadb -u PedidoClaro_user -p PedidoClaro < sql/schema.sql

CREATE TABLE IF NOT EXISTS clienta (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    telefono VARCHAR(20),
    notas TEXT,
    creada_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS producto (
    id INT AUTO_INCREMENT PRIMARY KEY,
    codigo VARCHAR(30) NOT NULL UNIQUE,
    nombre VARCHAR(100) NOT NULL,
    precio DECIMAL(10,2) NOT NULL,
    pagina_catalogo VARCHAR(20),
    activo BOOLEAN NOT NULL DEFAULT 1
);