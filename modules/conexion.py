import os
import sqlite3
import time

# Limpiar pantalla
def cls():
    os.system("cls" if os.name == "nt" else "clear")

# Rutas principales
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SQL_DIR = os.path.join(BASE_DIR, "SQL")
DB_PATH = os.path.join(SQL_DIR, "afis.db")
SCHEMA_PATH = os.path.join(SQL_DIR, "schema.sql")

def inicializar_db():
    os.makedirs(SQL_DIR, exist_ok=True)

    if os.path.exists(DB_PATH):
        print("La base de datos fue cargada previamente.")
        time.sleep(2)
        cls()
        return

    cls()
    print("Creando la base de datos AFIS...")
    time.sleep(2)

    try:
        with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
            schema = f.read()

        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.executescript(schema)
        conn.commit()
        conn.close()

        print("Base de datos creada correctamente a partir de schema.sql.")
        time.sleep(2)
        cls()

    except Exception as e:
        print(f"Error al crear la base de datos: {e}")
        time.sleep(3)
        cls()


def obtener_conexion():
    try:
        conn = sqlite3.connect(DB_PATH)
        return conn
    except Exception as e:
        print(f"Error al conectar con la base de datos: {e}")
        return None


if __name__ == "__main__":
    inicializar_db()
