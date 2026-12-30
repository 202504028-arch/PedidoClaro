from datetime import date

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from models.clientas import obtener_clienta
from models.pedidos import cambiar_entregado, crear_pedido, eliminar_pedido, saldo_clienta
from models.productos import crear_producto, existe_producto
from routes.validacion_producto import (
    CATEGORIAS,
    MARCAS,
    PUBLICOS,
    TEMPORADAS,
    leer_producto,
)

pedidos_bp = Blueprint("pedidos", __name__, url_prefix="/pedidos")

CANTIDAD_MAXIMA = 999
TALLA_MAXIMA = 10


def _entero(texto):
    try:
        return int(texto)
    except ValueError:
        return None


def _formulario(clienta, errores, datos, aviso=None):
    return render_template(
        "pedidos/formulario.html",
        clienta=clienta,
        errores=errores,
        datos=datos,
        aviso=aviso,
        hoy=date.today().isoformat(),
        marcas=MARCAS,
        publicos=PUBLICOS,
        categorias=CATEGORIAS,
        temporadas=TEMPORADAS,
    )


@pedidos_bp.route("/nuevo", methods=["GET", "POST"])
def nuevo():
    clienta_id = _entero(request.values.get("clienta_id", "").strip())
    clienta = obtener_clienta(clienta_id) if clienta_id else None
    if clienta is None:
        flash("Elige una clienta y pulsa «+ Pedido» desde su ficha.", "warning")
        return redirect(url_for("clientas.lista"))

    if request.method == "GET":
        return _formulario(clienta, [], {"cantidad": "1"})

    hoy = date.today()
    datos, valores, errores = leer_producto(request.form)

    entrega_texto = request.form.get("fecha_entrega", "").strip()
    talla = request.form.get("talla", "").strip()
    cantidad_texto = request.form.get("cantidad", "").strip() or "1"
    datos.update(
        {"fecha_entrega": entrega_texto, "talla": talla, "cantidad": cantidad_texto}
    )

    fecha_entrega = None
    if entrega_texto:
        try:
            fecha_entrega = date.fromisoformat(entrega_texto)
        except ValueError:
            errores.append("La fecha de entrega no es válida.")
        else:
            if fecha_entrega < hoy:
                errores.append("La fecha de entrega no puede ser anterior a hoy.")

    if len(talla) > TALLA_MAXIMA:
        errores.append(f"La talla no puede pasar de {TALLA_MAXIMA} caracteres.")

    cantidad = _entero(cantidad_texto)
    if cantidad is None or cantidad < 1:
        errores.append("La cantidad debe ser un entero, mínimo 1.")
    elif cantidad > CANTIDAD_MAXIMA:
        errores.append(f"La cantidad no puede pasar de {CANTIDAD_MAXIMA}.")

    if errores:
        return _formulario(clienta, errores, datos)

    confirmado = request.form.get("confirmar") == "1"
    if not confirmado and existe_producto(
        valores["marca"], valores["codigo"], valores["color"]
    ):
        aviso = "Ya existe un producto con este código y color. ¿Quieres guardarlo de todos modos?"
        return _formulario(clienta, [], datos, aviso)

    producto_id = crear_producto(valores)
    linea = {"producto_id": producto_id, "talla": talla or None, "cantidad": cantidad}
    try:
        _, total = crear_pedido(clienta["id"], [linea], hoy, fecha_entrega)
    except ValueError as error:
        return _formulario(clienta, [str(error)], datos)

    saldo = saldo_clienta(clienta["id"])
    flash(
        f"Pedido guardado. Total: ${total:.2f}. "
        f"Saldo de {clienta['nombre']}: ${saldo:.2f}.",
        "success",
    )
    return redirect(url_for("clientas.detalle", clienta_id=clienta["id"]))

@pedidos_bp.route("/<int:pedido_id>/entregado", methods=["POST"])
def entregado(pedido_id):
    marcar = request.form.get("entregado") == "1"
    pedido = cambiar_entregado(pedido_id, marcar)
    if pedido is None:
        abort(404)

    if marcar:
        flash(f"Pedido de {pedido['clienta']} marcado como entregado.", "success")
    else:
        flash(f"Pedido de {pedido['clienta']} devuelto a entregas.", "success")

    if request.form.get("volver") == "clienta":
        return redirect(url_for("clientas.detalle", clienta_id=pedido["clienta_id"]))
    return redirect(url_for("entregas.lista"))



@pedidos_bp.route("/<int:pedido_id>/eliminar", methods=["POST"])
def eliminar(pedido_id):
    pedido = eliminar_pedido(pedido_id)
    if pedido is None:
        abort(404)

    saldo = saldo_clienta(pedido["clienta_id"])
    flash(
        f"Pedido eliminado. Saldo de {pedido['clienta']}: ${saldo:.2f}.",
        "success",
    )
    return redirect(url_for("clientas.detalle", clienta_id=pedido["clienta_id"]))