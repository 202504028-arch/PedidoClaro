def leer_clienta(form):
    """Lee y valida el formulario de clienta. Devuelve (datos, errores)."""
    nombre = form.get("nombre", "").strip()
    telefono = form.get("telefono", "").strip()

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
    return datos, errores