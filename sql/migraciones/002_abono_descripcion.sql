-- Cambio aplicado a la base el 2026-12-11 (historia 4.1).
-- Aplicar una sola vez. Quien instale desde cero usa schema.sql, que ya lo incluye.

ALTER TABLE abono RENAME COLUMN notas TO descripcion;

ALTER TABLE abono
    ADD CONSTRAINT chk_abono_monto CHECK (monto > 0);