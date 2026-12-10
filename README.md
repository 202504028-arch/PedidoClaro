## Requisitos
- Python 3.13 (con Python 3.15 falla `mysql-connector-python`, por `ssl.PROTOCOL_TLSv1`)
- MariaDB

## Instalación
```bash
python3.13 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

1. Crea un archivo `.env` en la raíz con estas variables (no se sube a Git):

   ```
   DB_HOST=localhost
   DB_USER=tu_usuario
   DB_PASSWORD=tu_contraseña
   DB_NAME=PedidoClaro
   ```

2. Crea las tablas desde la terminal:

   ```bash
   mariadb -u tu_usuario -p PedidoClaro < sql/schema.sql
   ```

## Estado
Sprint 1 en curso. Base de datos creada y conexión lista. Historia 1.1 (registrar clienta) en desarrollo.