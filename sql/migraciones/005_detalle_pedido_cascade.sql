-- 3.4 Eliminar un pedido: al borrar un pedido se borran sus líneas.
ALTER TABLE detalle_pedido
  DROP FOREIGN KEY `1`,
  ADD CONSTRAINT fk_detalle_pedido_pedido
    FOREIGN KEY (pedido_id) REFERENCES pedido (id) ON DELETE CASCADE;