from datetime import date

from flask import Blueprint, render_template

from models.pedidos import entregas_pendientes

entregas_bp = Blueprint("entregas", __name__, url_prefix="/entregas")


@entregas_bp.route("/")
def lista():
    hoy = date.today()
    grupos = entregas_pendientes(hoy)
    return render_template(
        "entregas/lista.html",
        grupos=grupos,
        hay_entregas=any(grupos.values()),
    )