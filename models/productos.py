from db import get_connection

# Texto con el que se muestra un producto en listas y selectores:
# su nombre si lo tiene; si no, "marca código color".
# Es una constante nuestra (no viene del usuario), por eso es seguro
# ponerla dentro del SQL.
ETIQUETA_SQL = "COALESCE(NULLIF(nombre, ''), CONCAT_WS(' ', marca, codigo, color))"


def existe_producto(marca, codigo, color, excluir_id=None):
    """True si ya hay otro producto activo con esa marca, código y color."""
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT COUNT(*) FROM producto "
            "WHERE marca = %s AND codigo = %s AND color <=> %s AND activo = 1 "
            "AND id <> %s",
            (marca, codigo, color, excluir_id or 0),
        )
        (total,) = cursor.fetchone()
        return total > 0
    finally:
        conn.close()


def crear_producto(valores):
    """valores: diccionario con marca, codigo, precio y los campos opcionales."""
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO producto
                (marca, codigo, color, pagina_catalogo, nombre,
                 categoria, publico, temporada, precio)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """,
            (
                valores["marca"],
                valores["codigo"],
                valores["color"],
                valores["pagina_catalogo"],
                valores["nombre"],
                valores["categoria"],
                valores["publico"],
                valores["temporada"],
                valores["precio"],
            ),
        )
        conn.commit()
        return cursor.lastrowid
    finally:
        conn.close()


def actualizar_producto(producto_id, valores):
    """Cambia los datos del producto. No toca los precios ya guardados en pedidos."""
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            """
            UPDATE producto
            SET marca = %s, codigo = %s, color = %s, pagina_catalogo = %s,
                nombre = %s, categoria = %s, publico = %s, temporada = %s,
                precio = %s
            WHERE id = %s AND activo = 1
            """,
            (
                valores["marca"],
                valores["codigo"],
                valores["color"],
                valores["pagina_catalogo"],
                valores["nombre"],
                valores["categoria"],
                valores["publico"],
                valores["temporada"],
                valores["precio"],
                producto_id,
            ),
        )
        conn.commit()
    finally:
        conn.close()


def listar_productos():
    conn = get_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            f"""
            SELECT id, marca, codigo, color, pagina_catalogo, nombre,
                   categoria, publico, temporada, precio,
                   {ETIQUETA_SQL} AS etiqueta
            FROM producto
            WHERE activo = 1
            ORDER BY marca, codigo, color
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
            f"SELECT id, precio, {ETIQUETA_SQL} AS etiqueta "
            "FROM producto WHERE id = %s AND activo = 1",
            (producto_id,),
        )
        return cursor.fetchone()
    finally:
        conn.close()


def obtener_producto_completo(producto_id):
    conn = get_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            "SELECT id, marca, codigo, color, pagina_catalogo, nombre, "
            "categoria, publico, temporada, precio "
            "FROM producto WHERE id = %s AND activo = 1",
            (producto_id,),
        )
        return cursor.fetchone()
    finally:
        conn.close()