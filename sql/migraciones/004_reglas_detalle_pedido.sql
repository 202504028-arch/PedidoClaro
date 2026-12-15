-- 004: reglas de integridad en detalle_pedido
-- Historia 3.2 (#22). La base rechaza cantidades y precios que no sean positivos,
-- igual que ya lo hace el servidor.

ALTER TABLE detalle_pedido
  ADD CONSTRAINT chk_detalle_cantidad CHECK (cantidad > 0),
  ADD CONSTRAINT chk_detalle_precio CHECK (precio_unitario > 0);
  