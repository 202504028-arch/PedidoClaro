"""Genera los tickets en PDF (formato angosto de 80 mm).

Las funciones reciben datos ya listos y devuelven los bytes del PDF;
no consultan la base de datos.
"""

from fpdf import FPDF

ANCHO = 80          # mm, ancho del ticket
MARGEN = 4          # mm
ANCHO_UTIL = ANCHO - 2 * MARGEN
ALTO_PRUEBA = 600   # mm, página grande solo para medir cuánto ocupa el contenido


def _latin1(texto):
    # Las fuentes básicas del PDF solo conocen latin-1; lo demás se cambia por «?».
    return str(texto).encode("latin-1", "replace").decode("latin-1")


def _dinero(valor):
    return f"${valor:,.2f}"


def _fecha(fecha):
    return fecha.strftime("%d/%m/%Y")


def _nuevo_pdf(alto):
    pdf = FPDF(unit="mm", format=(ANCHO, alto))
    pdf.set_margins(MARGEN, MARGEN, MARGEN)
    pdf.set_auto_page_break(False)
    pdf.add_page()
    pdf.set_font("Courier", size=9)
    return pdf


def _linea(pdf, texto, estilo="", tamano=9, alineacion="L"):
    pdf.set_font("Courier", estilo, tamano)
    pdf.multi_cell(
        ANCHO_UTIL, 4.5, _latin1(texto), align=alineacion,
        new_x="LMARGIN", new_y="NEXT",
    )


def _fila(pdf, izquierda, derecha, estilo="", tamano=9):
    pdf.set_font("Courier", estilo, tamano)
    ancho_derecha = 24
    pdf.cell(ANCHO_UTIL - ancho_derecha, 4.5, _latin1(izquierda))
    pdf.cell(
        ancho_derecha, 4.5, _latin1(derecha), align="R",
        new_x="LMARGIN", new_y="NEXT",
    )


def _separador(pdf):
    pdf.ln(1.5)
    y = pdf.get_y()
    pdf.set_dash_pattern(dash=1, gap=1)
    pdf.line(MARGEN, y, ANCHO - MARGEN, y)
    pdf.set_dash_pattern()
    pdf.ln(2.5)


def _encabezado(pdf, datos):
    _linea(pdf, datos["negocio"].upper(), "B", 11, "C")
    _separador(pdf)
    _linea(pdf, f"Clienta: {datos['clienta']}")


def _dibujar_pedido(pdf, datos):
    _encabezado(pdf, datos)
    _linea(pdf, f"Pedido del {_fecha(datos['fecha_pedido'])}")
    entrega = datos["fecha_entrega"]
    _linea(pdf, f"Entrega: {_fecha(entrega) if entrega else 'sin fecha'}")
    _separador(pdf)

    _fila(pdf, "Producto", "Importe", "B")
    for linea in datos["lineas"]:
        _linea(pdf, f"{linea['cantidad']} x {linea['nombre']}")
        detalle = f"  {_dinero(linea['precio_unitario'])} c/u"
        if linea["talla"]:
            detalle = f"  talla {linea['talla']} - {_dinero(linea['precio_unitario'])} c/u"
        importe = linea["cantidad"] * linea["precio_unitario"]
        _fila(pdf, detalle, _dinero(importe))
    _separador(pdf)

    _fila(pdf, "TOTAL", _dinero(datos["total"]), "B", 11)
    _separador(pdf)
    _fila(pdf, "Saldo pendiente", _dinero(datos["saldo"]))
    pdf.ln(3)
    _linea(pdf, "¡Gracias por tu compra!", "", 9, "C")


def _dibujar_estado(pdf, datos):
    _encabezado(pdf, datos)
    _linea(pdf, f"Estado de cuenta al {_fecha(datos['fecha'])}")
    _separador(pdf)

    _linea(pdf, "PEDIDOS", "B")
    for pedido in datos["pedidos"]:
        _fila(pdf, _fecha(pedido["fecha"]), _dinero(pedido["total"]))
    _fila(pdf, "Total de pedidos", _dinero(datos["total_pedidos"]), "B")
    _separador(pdf)

    _linea(pdf, "ABONOS", "B")
    for abono in datos["abonos"]:
        _fila(pdf, _fecha(abono["fecha"]), _dinero(abono["monto"]))
    _fila(pdf, "Total abonado", _dinero(datos["total_abonado"]), "B")
    _separador(pdf)

    _fila(pdf, "SALDO PENDIENTE", _dinero(datos["saldo"]), "B", 11)
    pdf.ln(3)
    _linea(pdf, "¡Gracias por tu preferencia!", "", 9, "C")


def _generar(dibujar, datos):
    """Dibuja dos veces: la primera mide el alto, la segunda hace el PDF final."""
    prueba = _nuevo_pdf(ALTO_PRUEBA)
    dibujar(prueba, datos)
    alto = prueba.get_y() + MARGEN

    pdf = _nuevo_pdf(alto)
    dibujar(pdf, datos)
    return bytes(pdf.output())


def ticket_pedido(datos):
    """datos: negocio, clienta, fecha_pedido, fecha_entrega, lineas, total, saldo."""
    return _generar(_dibujar_pedido, datos)


def ticket_estado_cuenta(datos):
    """datos: negocio, clienta, fecha, pedidos, abonos, total_pedidos,
    total_abonado, saldo."""
    return _generar(_dibujar_estado, datos)