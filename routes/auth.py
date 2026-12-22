import hmac

from flask import Blueprint, flash, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash

from config import APP_CLAVE_HASH, APP_USUARIO

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("auth/login.html", error=False)

    usuario = request.form.get("usuario", "")
    clave = request.form.get("clave", "")

    usuario_ok = hmac.compare_digest(usuario.encode(), APP_USUARIO.encode())
    clave_ok = check_password_hash(APP_CLAVE_HASH, clave)

    if not (usuario_ok and clave_ok):
        return render_template("auth/login.html", error=True), 401

    session.clear()
    session["autenticado"] = True
    return redirect(url_for("clientas.lista"))


@auth_bp.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("auth.login"))