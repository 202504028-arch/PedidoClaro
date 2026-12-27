from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from models.productos import (
    actualizar_producto,
    crear_producto,
    existe_producto,
    listar_productos,
    obtener_producto_completo,
)
from routes.validacion_producto import (
    CATEGORIAS,
    MARCAS,
    PUBLICOS,
    TEMPORADAS,
    leer_producto,
)

productos_bp = Blueprint("productos", __name__, url_prefix="/productos")


def _formulario(errores, datos, aviso=None, editando=None):
    return render_template(
        "productos/formulario.html",
        errores=errores,
        datos=datos,
        aviso=aviso,
        editando=editando,
        marcas=MARCAS,
        publicos=PUBLICOS,
        categorias=CATEGORIAS,
        temporadas=TEMPORADAS,
    )


def _datos_desde_producto(producto):
    """Convierte un producto de la base de datos en los datos del formulario."""
    marca = producto["marca"] or ""
    if marca in MARCAS or not marca:
        marca_select, marca_otra = marca, ""
    else:
        marca_select, marca_otra = "__otra__", marca
    return {
        "marca": marca_select,
        "marca_otra": marca_otra,
        "codigo": producto["codigo"] or "",
        "pagina_catalogo": producto["pagina_catalogo"] or "",
        "precio": str(producto["precio"]),
        "color": producto["color"] or "",
        "nombre": producto["nombre"] or "",
        "categoria": producto["categoria"] or "",
        "publico": producto["publico"] or "",
        "temporada": producto["temporada"] or "",
    }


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


@productos_bp.route("/<int:producto_id>/editar", methods=["GET", "POST"])
def editar(producto_id):
    producto = obtener_producto_completo(producto_id)
    if producto is None:
        abort(404)

    if request.method == "GET":
        return _formulario(
            [], _datos_desde_producto(producto), editando=producto_id
        )

    datos, valores, errores = leer_producto(request.form)
    if errores:
        return _formulario(errores, datos, editando=producto_id)

    confirmado = request.form.get("confirmar") == "1"
    if not confirmado and existe_producto(
        valores["marca"], valores["codigo"], valores["color"],
        excluir_id=producto_id,
    ):
        return _formulario(
            [],
            datos,
            aviso="Ya existe otro producto con ese código y color.",
            editando=producto_id,
        )

    actualizar_producto(producto_id, valores)
    flash("Producto actualizado.", "success")
    return redirect(url_for("productos.lista"))