from flask import Blueprint, flash, jsonify, redirect, render_template, request, url_for

from models.productos import (
    crear_producto,
    existe_producto,
    listar_productos,
    obtener_producto,
)
from routes.validacion_producto import (
    CATEGORIAS,
    MARCAS,
    PUBLICOS,
    TEMPORADAS,
    leer_producto,
)

productos_bp = Blueprint("productos", __name__, url_prefix="/productos")


def _formulario(errores, datos, aviso=None):
    return render_template(
        "productos/formulario.html",
        errores=errores,
        datos=datos,
        aviso=aviso,
        marcas=MARCAS,
        publicos=PUBLICOS,
        categorias=CATEGORIAS,
        temporadas=TEMPORADAS,
    )


@productos_bp.route("/")
def lista():
    return render_template("productos/lista.html", productos=listar_productos())


@productos_bp.route("/nuevo", methods=["GET", "POST"])
def nuevo():
    if request.method == "GET":
        return _formulario([], {})

    datos, valores, errores = leer_producto(request.form)
    if errores:
        return _formulario(errores, datos)

    confirmado = request.form.get("confirmar") == "1"
    if not confirmado and existe_producto(
        valores["marca"], valores["codigo"], valores["color"]
    ):
        return _formulario(
            [],
            datos,
            aviso="Ya existe un producto con ese código y color.",
        )

    crear_producto(valores)
    flash("Producto guardado.", "success")
    return redirect(url_for("productos.lista"))
@productos_bp.route("/rapido", methods=["POST"])
def crear_rapido():
    """Guarda un producto desde la ventana del pedido y responde en JSON."""
    datos, valores, errores = leer_producto(request.form)
    if errores:
        return jsonify({"ok": False, "errores": errores}), 400

    confirmado = request.form.get("confirmar") == "1"
    if not confirmado and existe_producto(
        valores["marca"], valores["codigo"], valores["color"]
    ):
        return jsonify({
            "ok": False,
            "repetido": True,
            "errores": ["Ya existe un producto con ese código y color."],
        }), 409

    producto = obtener_producto(crear_producto(valores))
    return jsonify({
        "ok": True,
        "producto": {
            "id": producto["id"],
            "etiqueta": producto["etiqueta"],
            "precio": str(producto["precio"]),
        },
    })