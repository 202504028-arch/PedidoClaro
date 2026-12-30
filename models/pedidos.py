from db import get_connection
from datetime import timedelta


def crear_pedido(clienta_id, lineas, fecha_pedido, fecha_entrega):
    """Guarda un pedido con varias líneas en una sola transacción.

    lineas: lista de diccionarios {"producto_id", "talla", "cantidad"}.
    Devuelve (pedido_id, total).
    """
    if not lineas:
        raise ValueError("El pedido necesita al menos un producto.")

    conn = get_connection()
    try:
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO pedido (clienta_id, fecha_pedido, fecha_entrega) "
            "VALUES (%s, %s, %s)",
            (clienta_id, fecha_pedido, fecha_entrega),
        )
        pedido_id = cursor.lastrowid

        total = 0
        for linea in lineas:
            cursor.execute(
                "SELECT precio FROM producto WHERE id = %s AND activo = 1",
                (linea["producto_id"],),
            )
            fila = cursor.fetchone()
            if fila is None:
                raise ValueError("Uno de los productos ya no está disponible.")
            precio_unitario = fila[0]

            cursor.execute(
                "INSERT INTO detalle_pedido "
                "(pedido_id, producto_id, talla, cantidad, precio_unitario) "
                "VALUES (%s, %s, %s, %s, %s)",
                (pedido_id, linea["producto_id"], linea["talla"],
                 linea["cantidad"], precio_unitario),
            )
            total += precio_unitario * linea["cantidad"]

        conn.commit()
        return pedido_id, total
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
def entregas_pendientes(hoy):
    """Pedidos sin entregar, agrupados para la pantalla de entregas.

    Devuelve un diccionario con cuatro listas:
    atrasadas (fecha anterior a hoy), hoy, semana (de mañana a 7 días
    después de hoy) y sin_fecha. Los pedidos con fecha posterior no salen.
    """
    limite = hoy + timedelta(days=7)

    conn = get_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            """
            SELECT p.id,
                   p.clienta_id,
                   c.nombre AS clienta,
                   p.fecha_entrega,
                   COALESCE(SUM(d.cantidad * d.precio_unitario), 0) AS total,
                   GROUP_CONCAT(
                       CONCAT(
                           d.cantidad, ' × ',
                           COALESCE(NULLIF(pr.nombre, ''),
                                    CONCAT_WS(' ', pr.marca, pr.codigo, pr.color)),
                           IF(d.talla IS NULL OR d.talla = '', '',
                              CONCAT(' (talla ', d.talla, ')'))
                       )
                       ORDER BY d.id SEPARATOR '\n'
                   ) AS productos
            FROM pedido p
            JOIN clienta c ON c.id = p.clienta_id
            LEFT JOIN detalle_pedido d ON d.pedido_id = p.id
            LEFT JOIN producto pr ON pr.id = d.producto_id
            WHERE p.entregado = 0
              AND (p.fecha_entrega IS NULL OR p.fecha_entrega <= %s)
            GROUP BY p.id, p.clienta_id, c.nombre, p.fecha_entrega
            ORDER BY p.fecha_entrega IS NULL, p.fecha_entrega, p.id
            """,
            (limite,),
        )
        filas = cursor.fetchall()
    finally:
        conn.close()

    grupos = {"atrasadas": [], "hoy": [], "semana": [], "sin_fecha": []}
    for fila in filas:
        fila["productos"] = fila["productos"].split("\n") if fila["productos"] else []
        fecha = fila["fecha_entrega"]
        if fecha is None:
            grupos["sin_fecha"].append(fila)
        elif fecha < hoy:
            grupos["atrasadas"].append(fila)
        elif fecha == hoy:
            grupos["hoy"].append(fila)
        else:
            grupos["semana"].append(fila)
    return grupos
def cambiar_entregado(pedido_id, entregado):
    """Marca (True) o desmarca (False) un pedido como entregado.

    Devuelve un diccionario con el id y el nombre de la clienta del pedido,
    o None si el pedido no existe.
    """
    conn = get_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            "SELECT p.clienta_id, c.nombre AS clienta "
            "FROM pedido p JOIN clienta c ON c.id = p.clienta_id "
            "WHERE p.id = %s",
            (pedido_id,),
        )
        pedido = cursor.fetchone()
        if pedido is None:
            return None

        cursor.execute(
            "UPDATE pedido SET entregado = %s WHERE id = %s",
            (1 if entregado else 0, pedido_id),
        )
        conn.commit()
        return pedido
    finally:
        conn.close()



def eliminar_pedido(pedido_id):
    """Elimina un pedido; sus líneas se borran solas (ON DELETE CASCADE).

    Devuelve un diccionario con el id y el nombre de la clienta del pedido,
    o None si el pedido no existe.
    """
    conn = get_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            "SELECT p.clienta_id, c.nombre AS clienta "
            "FROM pedido p JOIN clienta c ON c.id = p.clienta_id "
            "WHERE p.id = %s",
            (pedido_id,),
        )
        pedido = cursor.fetchone()
        if pedido is None:
            return None

        cursor.execute("DELETE FROM pedido WHERE id = %s", (pedido_id,))
        conn.commit()
        return pedido
    finally:
        conn.close()