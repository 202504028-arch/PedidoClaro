from db import get_connection


def existe_codigo(codigo):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM producto WHERE codigo = %s", (codigo,))
        (total,) = cursor.fetchone()
        return total > 0
    finally:
        conn.close()


def crear_producto(nombre, marca, precio, categoria, publico, temporada, codigo):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO producto
                (codigo, nombre, marca, categoria, publico, temporada, precio)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            """,
            (codigo, nombre, marca, categoria, publico, temporada, precio),
        )
        conn.commit()
        return cursor.lastrowid
    finally:
        conn.close()


def listar_productos():
    conn = get_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            """
            SELECT id, codigo, nombre, marca, categoria, publico, temporada, precio
            FROM producto
            WHERE activo = 1
            ORDER BY nombre
            """
        )
        return cursor.fetchall()
    finally:
        conn.close()

def obtener_producto(producto_id):
    conn = get_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            "SELECT id, nombre, precio FROM producto WHERE id = %s AND activo = 1",
            (producto_id,),
        )
        return cursor.fetchone()
    finally:
        conn.close()