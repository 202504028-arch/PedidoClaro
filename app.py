from flask import Flask, redirect, url_for

from config import SECRET_KEY
from routes.clientas import clientas_bp
from routes.productos import productos_bp
from routes.pedidos import pedidos_bp
from routes.abonos import abonos_bp
from routes.entregas import entregas_bp
from routes.auth import auth_bp

app = Flask(__name__)
app.secret_key = SECRET_KEY
app.register_blueprint(clientas_bp)
app.register_blueprint(productos_bp)
app.register_blueprint(pedidos_bp)
app.register_blueprint(abonos_bp)
app.register_blueprint(entregas_bp)
app.register_blueprint(auth_bp)

@app.route("/")
def inicio():
    return redirect(url_for("clientas.lista"))


if __name__ == "__main__":
    app.run(debug=True)