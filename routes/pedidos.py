from datetime import date

from flask import Blueprint, flash, redirect, render_template, request, url_for

from models.clientas import listar_clientas, obtener_clienta
from models.pedidos import crear_pedido, saldo_clienta
from models.productos import listar_productos, obtener_producto
from routes.validacion_producto import CATEGORIAS, MARCAS, PUBLICOS, TEMPORADAS

pedidos_bp = Blueprint("pedidos", __name__, url_prefix="/pedidos")

CANTIDAD_MAXIMA = 999
MAX_LINEAS = 30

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
        marcas=MARCAS,
        publicos=PUBLICOS,
        categorias=CATEGORIAS,
        temporadas=TEMPORADAS,
    )


def _leer_lineas():
    """Lee las líneas (producto, talla, cantidad) tal como las mandó el formulario."""
    productos = request.form.getlist("producto_id")
    tallas = request.form.getlist("talla")
    cantidades = request.form.getlist("cantidad")
    if not (len(productos) == len(tallas) == len(cantidades)):
        return None
    return [
        {"producto_id": p.strip(), "talla": t.strip(), "cantidad": c.strip()}
        for p, t, c in zip(productos, tallas, cantidades)
    ]


@pedidos_bp.route("/nuevo", methods=["GET", "POST"])
def nuevo():
    if request.method == "GET":
        return _formulario(
            [],
            {"clienta_id": request.args.get("clienta_id", ""), "lineas": [{}]},
        )

    hoy = date.today()
    clienta_texto = request.form.get("clienta_id", "").strip()
    entrega_texto = request.form.get("fecha_entrega", "").strip()
    lineas_texto = _leer_lineas()

    datos = {
        "clienta_id": clienta_texto,
        "fecha_entrega": entrega_texto,
        "lineas": lineas_texto or [{}],
    }
    errores = []

    clienta_id = _entero(clienta_texto)
    clienta = obtener_clienta(clienta_id) if clienta_id else None
    if clienta is None:
        errores.append("Elige una clienta de la lista.")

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

    lineas = []
    if not lineas_texto:
        errores.append("El pedido necesita al menos un producto.")
    elif len(lineas_texto) > MAX_LINEAS:
        errores.append(f"Un pedido no puede tener más de {MAX_LINEAS} productos.")
    else:
        for numero, linea in enumerate(lineas_texto, start=1):
            producto_id = _entero(linea["producto_id"])
            producto = obtener_producto(producto_id) if producto_id else None
            if producto is None:
                errores.append(f"Producto {numero}: elige un producto de la lista.")

            if not linea["talla"]:
                errores.append(f"Producto {numero}: la talla es obligatoria.")
            elif len(linea["talla"]) > 10:
                errores.append(f"Producto {numero}: la talla no puede pasar de 10 caracteres.")

            cantidad = _entero(linea["cantidad"])
            if cantidad is None or cantidad < 1:
                errores.append(f"Producto {numero}: la cantidad debe ser un entero, mínimo 1.")
            elif cantidad > CANTIDAD_MAXIMA:
                errores.append(f"Producto {numero}: la cantidad no puede pasar de {CANTIDAD_MAXIMA}.")

            if producto is not None and cantidad and 1 <= cantidad <= CANTIDAD_MAXIMA:
                lineas.append(
                    {"producto_id": producto["id"], "talla": linea["talla"], "cantidad": cantidad}
                )

    if errores:
        return _formulario(errores, datos)

    try:
        _, total = crear_pedido(clienta["id"], lineas, hoy, fecha_entrega)
    except ValueError as error:
        return _formulario([str(error)], datos)

    saldo = saldo_clienta(clienta["id"])
    flash(
        f"Pedido guardado. Total: ${total:.2f}. "
        f"Saldo de {clienta['nombre']}: ${saldo:.2f}.",
        "success",
    )
    return redirect(url_for("clientas.lista"))