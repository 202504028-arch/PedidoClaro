from db import get_connection


def existe_nombre(nombre):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM clienta WHERE nombre = %s", (nombre,))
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
        cursor.execute("SELECT id, nombre FROM clienta WHERE id = %s", (clienta_id,))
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