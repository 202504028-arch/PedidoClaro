-- 003: el producto se adapta al catálogo real (código + color, nombre opcional)

-- El mismo código puede venir en varios colores: se quita lo "único".
ALTER TABLE producto DROP INDEX codigo;

-- Pero se busca mucho por código: un índice normal lo mantiene rápido.
ALTER TABLE producto ADD INDEX idx_producto_codigo (codigo);

-- El catálogo no trae nombre: pasa a ser opcional.
ALTER TABLE producto MODIFY nombre VARCHAR(100) NULL;

-- Color del artículo (Megashoes lo trae en el texto).
ALTER TABLE producto ADD COLUMN color VARCHAR(40) NULL AFTER codigo;