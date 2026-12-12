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