from datetime import date
from decimal import Decimal, InvalidOperation

from flask import Blueprint, flash, redirect, render_template, request, url_for

from models.abonos import crear_abono
from models.clientas import listar_clientas, obtener_clienta
from models.pedidos import saldo_clienta

abonos_bp = Blueprint("abonos", __name__, url_prefix="/abonos")

MONTO_MAXIMO = Decimal("99999999.99")


def _entero(texto):
    try:
        return int(texto)
    except ValueError:
        return None


def _formulario(errores, datos):
    return render_template(
        "abonos/formulario.html",
        errores=errores,
        datos=datos,
        clientas=listar_clientas(),
        hoy=date.today().isoformat(),
    )


@abonos_bp.route("/nuevo", methods=["GET", "POST"])
def nuevo():
    hoy = date.today()

    if request.method == "GET":
        datos = {
            "clienta_id": request.args.get("clienta_id", ""),
            "fecha": hoy.isoformat(),
        }
        return _formulario([], datos)

    clienta_texto = request.form.get("clienta_id", "").strip()
    monto_texto = request.form.get("monto", "").strip().replace(",", ".")
    fecha_texto = request.form.get("fecha", "").strip()
    descripcion = request.form.get("descripcion", "").strip()

    datos = {
        "clienta_id": clienta_texto,
        "monto": request.form.get("monto", "").strip(),
        "fecha": fecha_texto,
        "descripcion": descripcion,
    }
    errores = []

    clienta_id = _entero(clienta_texto)
    clienta = obtener_clienta(clienta_id) if clienta_id else None
    if clienta is None:
        errores.append("Elige una clienta de la lista.")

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

    if errores:
        return _formulario(errores, datos)

    crear_abono(clienta["id"], monto, fecha, descripcion or None)

    saldo = saldo_clienta(clienta["id"])
    if saldo < 0:
        texto_saldo = f"${abs(saldo):.2f} a favor"
    else:
        texto_saldo = f"${saldo:.2f}"
    flash(f"Abono guardado. Saldo de {clienta['nombre']}: {texto_saldo}.", "success")
    return redirect(url_for("clientas.lista"))