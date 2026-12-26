from datetime import date

from flask import (
    Blueprint, abort, flash, redirect, render_template, request, url_for,
)

from models.abonos import (
    actualizar_abono, crear_abono, eliminar_abono, obtener_abono,
)
from models.clientas import listar_clientas, obtener_clienta
from models.pedidos import saldo_clienta
from routes.validacion_abono import leer_abono

abonos_bp = Blueprint("abonos", __name__, url_prefix="/abonos")


def _entero(texto):
    try:
        return int(texto)
    except ValueError:
        return None


def _texto_saldo(clienta_id):
    saldo = saldo_clienta(clienta_id)
    if saldo < 0:
        return f"${abs(saldo):.2f} a favor"
    return f"${saldo:.2f}"


def _formulario(errores, datos):
    return render_template(
        "abonos/formulario.html",
        errores=errores,
        datos=datos,
        clientas=listar_clientas(),
        hoy=date.today().isoformat(),
    )


def _formulario_edicion(errores, datos, abono):
    return render_template(
        "abonos/formulario.html",
        errores=errores,
        datos=datos,
        clientas=[],
        editando=abono,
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
    flash(
        f"Abono guardado. Saldo de {clienta['nombre']}: "
        f"{_texto_saldo(clienta['id'])}.",
        "success",
    )
    return redirect(url_for("clientas.lista"))


@abonos_bp.route("/<int:abono_id>/editar", methods=["GET", "POST"])
def editar(abono_id):
    abono = obtener_abono(abono_id)
    if abono is None:
        abort(404)

    if request.method == "GET":
        datos = {
            "monto": str(abono["monto"]),
            "fecha": abono["fecha"].isoformat(),
            "descripcion": abono["descripcion"] or "",
        }
        return _formulario_edicion([], datos, abono)

    datos, valores, errores = leer_abono(request.form, date.today())
    if errores:
        return _formulario_edicion(errores, datos, abono)

    actualizar_abono(
        abono_id, valores["monto"], valores["fecha"], valores["descripcion"]
    )
    flash(
        f"Abono actualizado. Saldo de {abono['clienta']}: "
        f"{_texto_saldo(abono['clienta_id'])}.",
        "success",
    )
    return redirect(url_for("clientas.detalle", clienta_id=abono["clienta_id"]))

@abonos_bp.route("/<int:abono_id>/eliminar", methods=["POST"])
def eliminar(abono_id):
    abono = obtener_abono(abono_id)
    if abono is None:
        abort(404)

    eliminar_abono(abono_id)
    flash(
        f"Abono eliminado. Saldo de {abono['clienta']}: "
        f"{_texto_saldo(abono['clienta_id'])}.",
        "success",
    )
    return redirect(url_for("clientas.detalle", clienta_id=abono["clienta_id"]))