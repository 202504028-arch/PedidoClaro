from decimal import Decimal, InvalidOperation

MARCAS = ["Andrea", "Mega", "Ilusión", "Class"]
PUBLICOS = ["dama", "caballero", "niños"]
CATEGORIAS = ["Zapatos", "Ropa", "Bolsas", "Deportes"]
TEMPORADAS = ["Primavera-Verano", "Otoño-Invierno"]
PRECIO_MAXIMO = Decimal("99999999.99")

CAMPOS_TEXTO = (
    "marca", "marca_otra", "codigo", "color", "pagina_catalogo",
    "nombre", "categoria", "publico", "temporada",
)


def leer_producto(form):
    """Lee y valida un producto desde un formulario.

    Devuelve (datos, valores, errores):
      datos   -> lo que escribió la persona, para volver a pintar el formulario
      valores -> los datos ya limpios, listos para guardar
      errores -> lista de mensajes (vacía si todo está bien)
    """
    datos = {campo: form.get(campo, "").strip() for campo in CAMPOS_TEXTO}
    datos["precio"] = form.get("precio", "").strip()
    errores = []

    if datos["marca"] == "__otra__":
        marca = datos["marca_otra"]
    elif datos["marca"] in MARCAS:
        marca = datos["marca"]
    else:
        marca = ""
    if not marca:
        errores.append("La marca es obligatoria.")
    elif len(marca) > 50:
        errores.append("La marca no puede pasar de 50 caracteres.")

    if not datos["codigo"]:
        errores.append("El código es obligatorio.")
    elif len(datos["codigo"]) > 30:
        errores.append("El código no puede pasar de 30 caracteres.")

    if len(datos["pagina_catalogo"]) > 20:
        errores.append("La página no puede pasar de 20 caracteres.")
    if len(datos["color"]) > 40:
        errores.append("El color no puede pasar de 40 caracteres.")
    if len(datos["nombre"]) > 100:
        errores.append("El nombre no puede pasar de 100 caracteres.")
    if datos["categoria"] and datos["categoria"] not in CATEGORIAS:
        errores.append("La categoría no es válida.")
    if datos["publico"] and datos["publico"] not in PUBLICOS:
        errores.append("El público no es válido.")
    if datos["temporada"] and datos["temporada"] not in TEMPORADAS:
        errores.append("La temporada no es válida.")

    precio = None
    precio_texto = datos["precio"].replace(",", ".")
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

    valores = {
        "marca": marca,
        "codigo": datos["codigo"],
        "color": datos["color"] or None,
        "pagina_catalogo": datos["pagina_catalogo"] or None,
        "nombre": datos["nombre"] or None,
        "categoria": datos["categoria"] or None,
        "publico": datos["publico"] or None,
        "temporada": datos["temporada"] or None,
        "precio": precio,
    }
    return datos, valores, errores