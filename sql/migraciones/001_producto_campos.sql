-- Cambio aplicado a la base el 2026-12-10 (historia 2.1).
-- Ya está aplicado en la base local: no volver a ejecutarlo.
-- Quien instale desde cero usa schema.sql, que ya incluye estos campos.

ALTER TABLE producto
    ADD COLUMN marca VARCHAR(50) NOT NULL AFTER nombre,
    ADD COLUMN categoria VARCHAR(50) AFTER marca,
    ADD COLUMN publico VARCHAR(20) AFTER categoria,
    ADD COLUMN temporada VARCHAR(30) AFTER publico,
    MODIFY COLUMN codigo VARCHAR(30) NULL;

ALTER TABLE producto
    ADD CONSTRAINT chk_producto_precio CHECK (precio > 0);