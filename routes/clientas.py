from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from models.clientas import (
    abonos_de_clienta,
    crear_clienta,
    existe_nombre,
    listar_clientas_con_saldo,
    obtener_clienta,
    pedidos_de_clienta,
    totales_clienta,
)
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

    nombre = request.form.get("nombre", "").strip()
    telefono = request.form.get("telefono", "").strip()
    confirmar = request.form.get("confirmar") == "1"

    errores = []
    if not nombre:
        errores.append("El nombre es obligatorio.")
    elif len(nombre) > 50:
        errores.append("El nombre no puede pasar de 50 caracteres.")
    if telefono and not (telefono.isascii() and telefono.isdigit()):
        errores.append("El teléfono solo acepta números.")
    elif len(telefono) > 15:
        errores.append("El teléfono no puede pasar de 15 números.")

    datos = {"nombre": nombre, "telefono": telefono}

    if errores:
        return render_template(
            "clientas/formulario.html", errores=errores, datos=datos, duplicada=False
        )

    if not confirmar and existe_nombre(nombre):
        return render_template(
            "clientas/formulario.html", errores=[], datos=datos, duplicada=True
        )

    crear_clienta(nombre, telefono or None)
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