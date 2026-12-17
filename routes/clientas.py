from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from models.clientas import (
    abonos_de_clienta,
    actualizar_clienta,
    crear_clienta,
    existe_nombre,
    listar_clientas_con_saldo,
    obtener_clienta,
    pedidos_de_clienta,
    totales_clienta,
)
from routes.validacion_clienta import leer_clienta

clientas_bp = Blueprint("clientas", __name__, url_prefix="/clientas")


@clientas_bp.route("/")
def lista():
    return render_template(
        "clientas/lista.html", clientas=listar_clientas_con_saldo()
    )

@clientas_bp.route("/nueva", methods=["GET", "POST"])
def nueva():
    if request.method == "GET":
        return render_template(
            "clientas/formulario.html", errores=[], datos={}, duplicada=False
        )

    datos, errores = leer_clienta(request.form)
    confirmar = request.form.get("confirmar") == "1"

    if errores:
        return render_template(
            "clientas/formulario.html", errores=errores, datos=datos, duplicada=False
        )

    if not confirmar and existe_nombre(datos["nombre"]):
        return render_template(
            "clientas/formulario.html", errores=[], datos=datos, duplicada=True
        )

    crear_clienta(datos["nombre"], datos["telefono"] or None)
    flash("Clienta guardada.", "success")
    return redirect(url_for("clientas.lista"))

@clientas_bp.route("/<int:clienta_id>")
def detalle(clienta_id):
    clienta = obtener_clienta(clienta_id)
    if clienta is None:
        abort(404)
    total_pedidos, total_abonado, saldo = totales_clienta(clienta_id)
    return render_template(
        "clientas/detalle.html",
        clienta=clienta,
        total_pedidos=total_pedidos,
        total_abonado=total_abonado,
        saldo=saldo,
        pedidos=pedidos_de_clienta(clienta_id),
        abonos=abonos_de_clienta(clienta_id),
    )

@clientas_bp.route("/<int:clienta_id>/editar", methods=["GET", "POST"])
def editar(clienta_id):
    clienta = obtener_clienta(clienta_id)
    if clienta is None:
        abort(404)

    if request.method == "GET":
        datos = {"nombre": clienta["nombre"], "telefono": clienta["telefono"] or ""}
        return render_template(
            "clientas/formulario.html",
            errores=[], datos=datos, duplicada=False, editando=clienta_id,
        )

    datos, errores = leer_clienta(request.form)
    confirmar = request.form.get("confirmar") == "1"

    if errores:
        return render_template(
            "clientas/formulario.html",
            errores=errores, datos=datos, duplicada=False, editando=clienta_id,
        )

    if not confirmar and existe_nombre(datos["nombre"], excluir_id=clienta_id):
        return render_template(
            "clientas/formulario.html",
            errores=[], datos=datos, duplicada=True, editando=clienta_id,
        )

    actualizar_clienta(clienta_id, datos["nombre"], datos["telefono"] or None)
    flash("Cambios guardados.", "success")
    return redirect(url_for("clientas.detalle", clienta_id=clienta_id))