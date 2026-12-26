from datetime import date
from decimal import Decimal, InvalidOperation

MONTO_MAXIMO = Decimal("99999999.99")


def leer_abono(form, hoy):
    """Lee y valida monto, fecha y descripción. Devuelve (datos, valores, errores)."""
    monto_texto = form.get("monto", "").strip().replace(",", ".")
    fecha_texto = form.get("fecha", "").strip()
    descripcion = form.get("descripcion", "").strip()

    datos = {
        "monto": form.get("monto", "").strip(),
        "fecha": fecha_texto,
        "descripcion": descripcion,
    }
    errores = []

    monto = None
    if not monto_texto:
        errores.append("El monto es obligatorio.")
    else:
        try:
            monto = Decimal(monto_texto)
        except InvalidOperation:
            errores.append("El monto debe ser un número, por ejemplo 500 o 250.50.")
        else:
            if not monto.is_finite() or monto <= 0:
                errores.append("El monto debe ser mayor que 0.")
            elif monto > MONTO_MAXIMO:
                errores.append("El monto es demasiado grande.")
            elif monto != monto.quantize(Decimal("0.01")):
                errores.append("El monto acepta máximo dos decimales.")

    fecha = None
    try:
        fecha = date.fromisoformat(fecha_texto)
    except ValueError:
        errores.append("La fecha es obligatoria y debe ser válida.")
    else:
        if fecha > hoy:
            errores.append("La fecha del abono no puede ser futura.")

    if len(descripcion) > 200:
        errores.append("La descripción no puede pasar de 200 caracteres.")

    valores = {"monto": monto, "fecha": fecha, "descripcion": descripcion or None}
    return datos, valores, errores