from datetime import date

from flask import Blueprint, flash, redirect, render_template, request, url_for

from models.clientas import listar_clientas, obtener_clienta
from models.pedidos import crear_pedido, saldo_clienta
from models.productos import listar_productos, obtener_producto

pedidos_bp = Blueprint("pedidos", __name__, url_prefix="/pedidos")

CANTIDAD_MAXIMA = 999


def _entero(texto):
    try:
        return int(texto)
    except ValueError:
        return None


def _formulario(errores, datos):
    return render_template(
        "pedidos/formulario.html",
        errores=errores,
        datos=datos,
        clientas=listar_clientas(),
        productos=listar_productos(),
        hoy=date.today().isoformat(),
    )


@pedidos_bp.route("/nuevo", methods=["GET", "POST"])
def nuevo():
    if request.method == "GET":
        return _formulario([], {"clienta_id": request.args.get("clienta_id", "")})
    
    hoy = date.today()
    clienta_texto = request.form.get("clienta_id", "").strip()
    producto_texto = request.form.get("producto_id", "").strip()
    talla = request.form.get("talla", "").strip()
    cantidad_texto = request.form.get("cantidad", "").strip()
    entrega_texto = request.form.get("fecha_entrega", "").strip()

    datos = {
        "clienta_id": clienta_texto,
        "producto_id": producto_texto,
        "talla": talla,
        "cantidad": cantidad_texto,
        "fecha_entrega": entrega_texto,
    }
    errores = []

    clienta_id = _entero(clienta_texto)
    clienta = obtener_clienta(clienta_id) if clienta_id else None
    if clienta is None:
        errores.append("Elige una clienta de la lista.")

    producto_id = _entero(producto_texto)
    producto = obtener_producto(producto_id) if producto_id else None
    if producto is None:
        errores.append("Elige un producto de la lista.")

    if not talla:
        errores.append("La talla es obligatoria.")
    elif len(talla) > 10:
        errores.append("La talla no puede pasar de 10 caracteres.")

    cantidad = _entero(cantidad_texto)
    if cantidad is None or cantidad < 1:
        errores.append("La cantidad debe ser un número entero, mínimo 1.")
    elif cantidad > CANTIDAD_MAXIMA:
        errores.append(f"La cantidad no puede pasar de {CANTIDAD_MAXIMA}.")

    fecha_entrega = None
    try:
        fecha_entrega = date.fromisoformat(entrega_texto)
    except ValueError:
        errores.append("La fecha de entrega es obligatoria y debe ser válida.")
    else:
        if fecha_entrega < hoy:
            errores.append(
                "La fecha de entrega no puede ser anterior a la fecha del pedido."
            )

    if errores:
        return _formulario(errores, datos)

    try:
        _, total = crear_pedido(
            clienta["id"], producto["id"], talla, cantidad, hoy, fecha_entrega
        )
    except ValueError as error:
        return _formulario([str(error)], datos)

    saldo = saldo_clienta(clienta["id"])
    flash(
        f"Pedido guardado. Total: ${total:.2f}. "
        f"Saldo de {clienta['nombre']}: ${saldo:.2f}.",
        "success",
    )
    return redirect(url_for("clientas.lista"))