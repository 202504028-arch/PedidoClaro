from db import get_connection


def crear_pedido(clienta_id, producto_id, talla, cantidad, fecha_pedido, fecha_entrega):
    conn = get_connection()
    try:
        cursor = conn.cursor()

        cursor.execute(
            "SELECT precio FROM producto WHERE id = %s AND activo = 1", (producto_id,)
        )
        fila = cursor.fetchone()
        if fila is None:
            raise ValueError("El producto no está disponible.")
        precio_unitario = fila[0]

        cursor.execute(
            "INSERT INTO pedido (clienta_id, fecha_pedido, fecha_entrega) "
            "VALUES (%s, %s, %s)",
            (clienta_id, fecha_pedido, fecha_entrega),
        )
        pedido_id = cursor.lastrowid

        cursor.execute(
            "INSERT INTO detalle_pedido "
            "(pedido_id, producto_id, talla, cantidad, precio_unitario) "
            "VALUES (%s, %s, %s, %s, %s)",
            (pedido_id, producto_id, talla, cantidad, precio_unitario),
        )

        conn.commit()
        return pedido_id, precio_unitario * cantidad
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def saldo_clienta(clienta_id):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT
                (SELECT COALESCE(SUM(d.cantidad * d.precio_unitario), 0)
                 FROM detalle_pedido d
                 JOIN pedido p ON p.id = d.pedido_id
                 WHERE p.clienta_id = %s)
                -
                (SELECT COALESCE(SUM(monto), 0)
                 FROM abono
                 WHERE clienta_id = %s)
            """,
            (clienta_id, clienta_id),
        )
        (saldo,) = cursor.fetchone()
        return saldo
    finally:
        conn.close()