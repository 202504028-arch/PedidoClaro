from db import get_connection


def existe_nombre(nombre, excluir_id=None):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT COUNT(*) FROM clienta WHERE nombre = %s AND id <> %s",
            (nombre, excluir_id or 0),
        )
        (total,) = cursor.fetchone()
        return total > 0
    finally:
        conn.close()


def crear_clienta(nombre, telefono):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO clienta (nombre, telefono) VALUES (%s, %s)",
            (nombre, telefono),
        )
        conn.commit()
        return cursor.lastrowid
    finally:
        conn.close()
def actualizar_clienta(clienta_id, nombre, telefono):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE clienta SET nombre = %s, telefono = %s WHERE id = %s",
            (nombre, telefono, clienta_id),
        )
        conn.commit()
    finally:
        conn.close()


def listar_clientas():
    conn = get_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT id, nombre, telefono FROM clienta ORDER BY nombre")
        return cursor.fetchall()
    finally:
        conn.close()
        
def obtener_clienta(clienta_id):
    conn = get_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            "SELECT id, nombre, telefono FROM clienta WHERE id = %s", (clienta_id,)
        )
        return cursor.fetchone()
    finally:
        conn.close()


def listar_clientas_con_saldo():
    conn = get_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            """
            SELECT
                c.id,
                c.nombre,
                c.telefono,
                COALESCE(
                    (SELECT SUM(d.cantidad * d.precio_unitario)
                     FROM pedido p
                     JOIN detalle_pedido d ON d.pedido_id = p.id
                     WHERE p.clienta_id = c.id), 0)
                - COALESCE(
                    (SELECT SUM(a.monto)
                     FROM abono a
                     WHERE a.clienta_id = c.id), 0) AS saldo
            FROM clienta c
            ORDER BY saldo DESC, c.nombre
            """
        )
        return cursor.fetchall()
    finally:
        conn.close()
def totales_clienta(clienta_id):
    """Devuelve (total_pedidos, total_abonado, saldo) de una clienta."""
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(
            "SELECT COALESCE(SUM(d.cantidad * d.precio_unitario), 0) "
            "FROM pedido p JOIN detalle_pedido d ON d.pedido_id = p.id "
            "WHERE p.clienta_id = %s", (clienta_id,))
        total_pedidos = cur.fetchone()[0]
        cur.execute(
            "SELECT COALESCE(SUM(monto), 0) FROM abono WHERE clienta_id = %s",
            (clienta_id,))
        total_abonado = cur.fetchone()[0]
        return total_pedidos, total_abonado, total_pedidos - total_abonado
    finally:
        conn.close()


def pedidos_de_clienta(clienta_id):
    conn = get_connection()
    try:
        cur = conn.cursor(dictionary=True)
        cur.execute(
            "SELECT p.id, p.fecha_pedido, p.fecha_entrega, p.entregado, "
            "SUM(d.cantidad * d.precio_unitario) AS total, "
            "GROUP_CONCAT(CONCAT(d.cantidad, ' × ', "
            "COALESCE(NULLIF(pr.nombre, ''), CONCAT_WS(' ', pr.marca, pr.codigo, pr.color)), "
            "IF(d.talla IS NULL OR d.talla = '', '', CONCAT(' (talla ', d.talla, ')'))) "
            "ORDER BY d.id SEPARATOR ', ') AS productos "
            "FROM pedido p "
            "JOIN detalle_pedido d ON d.pedido_id = p.id "
            "JOIN producto pr ON pr.id = d.producto_id "
            "WHERE p.clienta_id = %s "
            "GROUP BY p.id, p.fecha_pedido, p.fecha_entrega, p.entregado "
            "ORDER BY p.fecha_pedido DESC, p.id DESC", (clienta_id,))
        return cur.fetchall()
    finally:
        conn.close()

def abonos_de_clienta(clienta_id):
    conn = get_connection()
    try:
        cur = conn.cursor(dictionary=True)
        cur.execute(
            "SELECT id, fecha, monto, descripcion FROM abono "
            "WHERE clienta_id = %s ORDER BY fecha DESC, id DESC", (clienta_id,))
        return cur.fetchall()
    finally:
        conn.close()