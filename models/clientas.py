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