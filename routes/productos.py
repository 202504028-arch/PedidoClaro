from decimal import Decimal, InvalidOperation

from flask import Blueprint, flash, redirect, render_template, request, url_for

from models.productos import crear_producto, existe_codigo, listar_productos

productos_bp = Blueprint("productos", __name__, url_prefix="/productos")

MARCAS = ["Andrea", "Mega", "Ilusión", "Class"]
PUBLICOS = ["dama", "caballero", "niños"]
PRECIO_MAXIMO = Decimal("99999999.99")


def _formulario(errores, datos):
    return render_template(
        "productos/formulario.html",
        errores=errores,
        datos=datos,
        marcas=MARCAS,
        publicos=PUBLICOS,
    )


@productos_bp.route("/")
def lista():
    return render_template("productos/lista.html", productos=listar_productos())


@productos_bp.route("/nuevo", methods=["GET", "POST"])
def nuevo():
    if request.method == "GET":
        return _formulario([], {})

    nombre = request.form.get("nombre", "").strip()
    marca = request.form.get("marca", "").strip()
    marca_otra = request.form.get("marca_otra", "").strip()
    categoria = request.form.get("categoria", "").strip()
    publico = request.form.get("publico", "").strip()
    temporada = request.form.get("temporada", "").strip()
    codigo = request.form.get("codigo", "").strip()
    precio_texto = request.form.get("precio", "").strip().replace(",", ".")

    datos = {
        "nombre": nombre,
        "marca": marca,
        "marca_otra": marca_otra,
        "categoria": categoria,
        "publico": publico,
        "temporada": temporada,
        "codigo": codigo,
        "precio": request.form.get("precio", "").strip(),
    }
    errores = []

    if not nombre:
        errores.append("El nombre es obligatorio.")
    elif len(nombre) > 100:
        errores.append("El nombre no puede pasar de 100 caracteres.")

    if marca == "__otra__":
        marca_final = marca_otra
    elif marca in MARCAS:
        marca_final = marca
    else:
        marca_final = ""
    if not marca_final:
        errores.append("La marca es obligatoria.")
    elif len(marca_final) > 50:
        errores.append("La marca no puede pasar de 50 caracteres.")

    if len(categoria) > 50:
        errores.append("La categoría no puede pasar de 50 caracteres.")
    if publico and publico not in PUBLICOS:
        errores.append("El público no es válido.")
    if len(temporada) > 30:
        errores.append("La temporada no puede pasar de 30 caracteres.")

    if len(codigo) > 30:
        errores.append("El código no puede pasar de 30 caracteres.")
    elif codigo and existe_codigo(codigo):
        errores.append("Ya existe un producto con ese código.")

    precio = None
    if not precio_texto:
        errores.append("El precio es obligatorio.")
    else:
        try:
            precio = Decimal(precio_texto)
        except InvalidOperation:
            errores.append("El precio debe ser un número, por ejemplo 1099.90.")
        else:
            if not precio.is_finite() or precio <= 0:
                errores.append("El precio debe ser mayor que 0.")
            elif precio > PRECIO_MAXIMO:
                errores.append("El precio es demasiado grande.")
            elif precio != precio.quantize(Decimal("0.01")):
                errores.append("El precio acepta máximo dos decimales.")

    if errores:
        return _formulario(errores, datos)

    crear_producto(
        nombre,
        marca_final,
        precio,
        categoria or None,
        publico or None,
        temporada or None,
        codigo or None,
    )
    flash("Producto guardado.", "success")
    return redirect(url_for("productos.lista"))