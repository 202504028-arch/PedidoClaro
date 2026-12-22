from flask import Flask, redirect, request, session, url_for

from config import SECRET_KEY
from routes.auth import auth_bp
from routes.clientas import clientas_bp
from routes.productos import productos_bp
from routes.pedidos import pedidos_bp
from routes.abonos import abonos_bp
from routes.entregas import entregas_bp
from flask_wtf.csrf import CSRFProtect

app = Flask(__name__)
app.secret_key = SECRET_KEY
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
csrf = CSRFProtect(app)
app.register_blueprint(auth_bp)
app.register_blueprint(clientas_bp)
app.register_blueprint(productos_bp)
app.register_blueprint(pedidos_bp)
app.register_blueprint(abonos_bp)
app.register_blueprint(entregas_bp)


@app.before_request
def exigir_sesion():
    if request.endpoint in ("auth.login", "static"):
        return None
    if not session.get("autenticado"):
        return redirect(url_for("auth.login"))


@app.route("/")
def inicio():
    return redirect(url_for("clientas.lista"))


if __name__ == "__main__":
    app.run(debug=True)