import os
from dotenv import load_dotenv

load_dotenv()

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "database": os.getenv("DB_NAME"),
}

SECRET_KEY = os.getenv("SECRET_KEY")
APP_USUARIO = os.getenv("APP_USUARIO")
APP_CLAVE_HASH = os.getenv("APP_CLAVE_HASH")

for _nombre, _valor in (
    ("SECRET_KEY", SECRET_KEY),
    ("APP_USUARIO", APP_USUARIO),
    ("APP_CLAVE_HASH", APP_CLAVE_HASH),
):
    if not _valor:
        raise RuntimeError(f"Falta la variable {_nombre} en el archivo .env")