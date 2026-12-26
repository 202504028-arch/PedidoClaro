from datetime import date

from flask import Blueprint, flash, redirect, render_template, request, url_for

from models.abonos import crear_abono
from models.clientas import listar_clientas, obtener_clienta
from models.pedidos import saldo_clienta
from routes.validacion_abono import leer_abono

abonos_bp = Blueprint("abonos", __name__, url_prefix="/abonos")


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
    datos, valores, errores_abono = leer_abono(request.form, hoy)
    datos["clienta_id"] = clienta_texto

    errores = []
    clienta_id = _entero(clienta_texto)
    clienta = obtener_clienta(clienta_id) if clienta_id else None
    if clienta is None:
        errores.append("Elige una clienta de la lista.")
    errores += errores_abono

    if errores:
        return _formulario(errores, datos)

    crear_abono(
        clienta["id"], valores["monto"], valores["fecha"], valores["descripcion"]
    )

    saldo = saldo_clienta(clienta["id"])
    if saldo < 0:
        texto_saldo = f"${abs(saldo):.2f} a favor"
    else:
        texto_saldo = f"${saldo:.2f}"
    flash(f"Abono guardado. Saldo de {clienta['nombre']}: {texto_saldo}.", "success")
    return redirect(url_for("clientas.lista"))