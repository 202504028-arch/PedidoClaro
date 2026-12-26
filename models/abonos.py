from db import get_connection


def crear_abono(clienta_id, monto, fecha, descripcion):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO abono (clienta_id, monto, fecha, descripcion) "
            "VALUES (%s, %s, %s, %s)",
            (clienta_id, monto, fecha, descripcion),
        )
        conn.commit()
        return cursor.lastrowid
    finally:
        conn.close()


def obtener_abono(abono_id):
    conn = get_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            "SELECT a.id, a.clienta_id, a.monto, a.fecha, a.descripcion, "
            "c.nombre AS clienta "
            "FROM abono a JOIN clienta c ON c.id = a.clienta_id "
            "WHERE a.id = %s",
            (abono_id,),
        )
        return cursor.fetchone()
    finally:
        conn.close()


def actualizar_abono(abono_id, monto, fecha, descripcion):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE abono SET monto = %s, fecha = %s, descripcion = %s "
            "WHERE id = %s",
            (monto, fecha, descripcion, abono_id),
        )
        conn.commit()
    finally:
        conn.close()


def eliminar_abono(abono_id):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM abono WHERE id = %s", (abono_id,))
        conn.commit()
    finally:
        conn.close()