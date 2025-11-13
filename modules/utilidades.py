import os
import sqlite3
from modules.conexion import obtener_conexion

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SQL_DIR = os.path.join(BASE_DIR, "SQL")

def cls():
    os.system("cls" if os.name == "nt" else "clear")

def ejecutar_script(nombre_archivo, parametros=()):
    ruta = os.path.join(SQL_DIR, nombre_archivo)
    with open(ruta, "r", encoding="utf-8") as f:
        script = f.read()
    conn = obtener_conexion()
    cursor = conn.cursor()
    cursor.execute(script, parametros)
    conn.commit()
    conn.close()

def ejecutar_consulta(nombre_archivo, parametros=()):
    ruta = os.path.join(SQL_DIR, nombre_archivo)
    with open(ruta, "r", encoding="utf-8") as f:
        script = f.read()
    conn = obtener_conexion()
    cursor = conn.cursor()
    cursor.execute(script, parametros)
    resultado = cursor.fetchall()
    conn.close()
    return resultado
