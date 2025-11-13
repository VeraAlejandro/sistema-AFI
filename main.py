import time
import os
from modules.conexion import inicializar_db
from modules.registro import registrar_alumno, registrar_admin
from modules.registro import login_alumno, login_admin

# ==========================
# FUNCIÓN PARA LIMPIAR PANTALLA
# ==========================
def cls():
    os.system("cls" if os.name == "nt" else "clear")

# ==========================
# MENÚ PRINCIPAL
# ==========================
def menu_principal():
    while True:
        cls()
        print("===== MENÚ PRINCIPAL =====\n")
        print("1. Ingresar como administrador")
        print("2. Ingresar como alumno")
        print("3. Registrar administrador")
        print("4. Registrar alumno")
        print("5. Salir")
        print("-" * 40)
        opcion = input("Seleccione una opción: ")

        match opcion:
            case "1":
                admin = login_admin()  # 🔹 Aquí se pide login
                if admin:
                    menu_administrador(admin)  # 🔹 Si el login es correcto, abre el menú del admin
            case "2":
                alumno = login_alumno()  # 🔹 Login de alumno
                if alumno:
                    menu_alumno(alumno)
            case "3":
                registrar_admin()
            case "4":
                registrar_alumno()
            case "5":
                print("\nSaliendo del sistema...")
                time.sleep(1.5)
                break
            case _:
                print("\nOpción no válida.")
                time.sleep(2)

# ==========================
# MENÚ DE ALUMNO
# ==========================
def menu_alumno(alumno):
    while True:
        cls()
        print("===== MENÚ DE ALUMNO =====\n")
        print("1. Registrar una AFI")
        print("2. Ver historial de AFIs realizadas y no realizadas")
        print("3. Ver AFIs disponibles")
        print("4. Confirmar asistencia de AFI")
        print("5. Regresar al menú principal")
        print("-" * 40)
        opcion = input("Ingrese con número la opción a realizar: ")

        match opcion:
            case "1":
                registrar_afi_alumno(alumno)
            case "2":
                ver_historial_afi(alumno)
            case "3":
                ver_afis_disponibles()
            case "4":
                confirmar_asistencia(alumno)
            case "5":
                break
            case _:
                print("\nOpción no válida.")
        time.sleep(2)


# ==========================
# 1️⃣ Registrar una AFI
# ==========================
def registrar_afi_alumno(alumno):
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()

        # Mostrar AFIs disponibles
        cursor.execute("SELECT id_afi, name, type, hours FROM AFI")
        afis = cursor.fetchall()

        if not afis:
            print("\n⚠️ No hay AFIs registradas en el sistema.")
            time.sleep(2)
            return

        print("\n=== AFIs DISPONIBLES ===")
        for afi in afis:
            print(f"ID: {afi[0]} | {afi[1]} ({afi[2]}) - {afi[3]} horas")

        id_afi = input("\nIngrese el ID de la AFI que desea registrar: ").strip()

        # Verificar si ya está registrada
        cursor.execute("""
            SELECT * FROM AFI_Registration 
            WHERE enrollment = ? AND id_afi = ?
        """, (alumno[0], id_afi))
        existente = cursor.fetchone()

        if existente:
            print("\n⚠️ Ya te has registrado en esta AFI.")
            time.sleep(2)
            return

        # Registrar
        cursor.execute("""
            INSERT INTO AFI_Registration (enrollment, id_afi, attendance)
            VALUES (?, ?, 'No')
        """, (alumno[0], id_afi))
        conexion.commit()

        print("\n✅ Te has registrado correctamente en la AFI.")
        time.sleep(2)

    except Exception as e:
        print(f"\n❌ Error al registrar AFI: {e}")
        time.sleep(2)
    finally:
        conexion.close()


# ==========================
# 2️⃣ Ver historial de AFIs
# ==========================
def ver_historial_afi(alumno):
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT A.name, A.type, A.hours, R.attendance, R.registration_date
            FROM AFI_Registration R
            JOIN AFI A ON R.id_afi = A.id_afi
            WHERE R.enrollment = ?
        """, (alumno[0],))
        historial = cursor.fetchall()

        if not historial:
            print("\n⚠️ No tienes AFIs registradas todavía.")
            time.sleep(2)
            return

        print("\n=== HISTORIAL DE AFIs ===")
        for afi in historial:
            print(f"• {afi[0]} ({afi[1]}) - {afi[2]} hrs | Asistencia: {afi[3]} | Fecha: {afi[4]}")

        input("\nPresiona ENTER para continuar...")

    except Exception as e:
        print(f"\n❌ Error al mostrar historial: {e}")
        time.sleep(2)
    finally:
        conexion.close()


# ==========================
# 3️⃣ Ver AFIs disponibles
# ==========================
def ver_afis_disponibles():
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()

        cursor.execute("SELECT id_afi, name, description, date, place, type, hours FROM AFI")
        afis = cursor.fetchall()

        if not afis:
            print("\n⚠️ No hay AFIs disponibles en este momento.")
            time.sleep(2)
            return

        print("\n=== AFIs DISPONIBLES ===")
        for afi in afis:
            print(f"""
ID: {afi[0]}
Nombre: {afi[1]}
Descripción: {afi[2]}
Fecha: {afi[3]}
Lugar: {afi[4]}
Tipo: {afi[5]}
Horas: {afi[6]}
-----------------------------""")

        input("\nPresiona ENTER para continuar...")

    except Exception as e:
        print(f"\n❌ Error al listar AFIs: {e}")
        time.sleep(2)
    finally:
        conexion.close()


# ==========================
# 4️⃣ Confirmar asistencia
# ==========================
def confirmar_asistencia(alumno):
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()

        # Mostrar las AFIs registradas con asistencia "No"
        cursor.execute("""
            SELECT R.id_registration, A.name, A.date, A.place
            FROM AFI_Registration R
            JOIN AFI A ON R.id_afi = A.id_afi
            WHERE R.enrollment = ? AND R.attendance = 'No'
        """, (alumno[0],))
        pendientes = cursor.fetchall()

        if not pendientes:
            print("\n✅ No tienes AFIs pendientes de confirmar.")
            time.sleep(2)
            return

        print("\n=== AFIs PENDIENTES DE ASISTENCIA ===")
        for afi in pendientes:
            print(f"ID Registro: {afi[0]} | {afi[1]} - {afi[2]} @ {afi[3]}")

        id_registro = input("\nIngrese el ID del registro que desea confirmar: ").strip()

        cursor.execute("""
            UPDATE AFI_Registration SET attendance = 'Si' WHERE id_registration = ?
        """, (id_registro,))
        conexion.commit()

        print("\n✅ Asistencia confirmada correctamente.")
        time.sleep(2)

    except Exception as e:
        print(f"\n❌ Error al confirmar asistencia: {e}")
        time.sleep(2)
    finally:
        conexion.close()

import time
from modules.utilidades import cls
from modules.conexion import obtener_conexion
from modules.registro import registrar_alumno


# ==========================
# MENÚ DE ADMINISTRADOR
# ==========================
def menu_administrador(admin):
    while True:
        cls()
        print("===== MENÚ DE ADMINISTRADOR =====\n")
        print("1. Registrar AFI")
        print("2. Registrar Carrera")
        print("3. Registrar Alumno")
        print("4. Ver Alumnos")
        print("5. Confirmar asistencia de alumnos a la AFI")
        print("6. Regresar al menú principal")
        print("-" * 40)
        opcion = input("Ingrese con número la opción a realizar: ")

        match opcion:
            case "1":
                registrar_afi()
            case "2":
                registrar_carrera()
            case "3":
                registrar_alumno()  # Reutilizamos la función que ya hiciste
            case "4":
                ver_alumnos()
            case "5":
                confirmar_asistencia_admin()
            case "6":
                break
            case _:
                print("\nOpción no válida.")
        time.sleep(2)


# ==========================
# 1️⃣ Registrar AFI
# ==========================
def registrar_afi():
    cls()
    print("=== Registrar AFI ===")

    nombre = input("Nombre de la AFI: ").strip()
    descripcion = input("Descripción: ").strip()
    fecha = input("Fecha (YYYY-MM-DD): ").strip()
    lugar = input("Lugar: ").strip()

    tipos_validos = ["Cultural", "Deportes", "Academica"]
    while True:
        tipo = input("Tipo (Cultural / Deportes / Academica): ").strip().capitalize()
        if tipo in tipos_validos:
            break
        print("\n❌ Tipo inválido. Debe ser: Cultural, Deportes o Academica.")

    horas = input("Horas asignadas: ").strip()

    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("""
            INSERT INTO AFI (name, description, date, place, type, hours)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (nombre, descripcion, fecha, lugar, tipo, horas))
        conexion.commit()
        print("\n✅ AFI registrada correctamente.")
    except Exception as e:
        print(f"\n❌ Error al registrar AFI: {e}")
    finally:
        conexion.close()
    time.sleep(2)


# ==========================
# 2️⃣ Registrar Carrera
# ==========================
def registrar_carrera():
    cls()
    print("=== Registrar Carrera ===")
    nombre = input("Nombre de la carrera: ").strip().upper()
    duracion = input("Duración en semestres: ").strip()

    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()

        # Verificar si ya existe
        cursor.execute("SELECT * FROM Career WHERE UPPER(name) = ?", (nombre,))
        if cursor.fetchone():
            print("\n⚠️ Ya existe una carrera con ese nombre.")
            time.sleep(2)
            return

        cursor.execute("INSERT INTO Career (name, semesters_duration) VALUES (?, ?)", (nombre, duracion))
        conexion.commit()
        print("\n✅ Carrera registrada correctamente.")
    except Exception as e:
        print(f"\n❌ Error al registrar carrera: {e}")
    finally:
        conexion.close()
    time.sleep(2)


# ==========================
# 4️⃣ Ver Alumnos
# ==========================
def ver_alumnos():
    cls()
    print("=== Lista de Alumnos Registrados ===")
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT S.enrollment, S.name, S.email, C.name
            FROM Student S
            JOIN Career C ON S.id_career = C.id_career
        """)
        alumnos = cursor.fetchall()

        if not alumnos:
            print("\n⚠️ No hay alumnos registrados.")
        else:
            for a in alumnos:
                print(f"Matrícula: {a[0]} | Nombre: {a[1]} | Correo: {a[2]} | Carrera: {a[3]}")
    except Exception as e:
        print(f"\n❌ Error al mostrar alumnos: {e}")
    finally:
        conexion.close()
    input("\nPresiona ENTER para continuar...")


# ==========================
# 5️⃣ Confirmar asistencia (admin)
# ==========================
def confirmar_asistencia_admin():
    cls()
    print("=== Confirmar Asistencia de Alumnos ===")

    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()

        # Mostrar todas las asistencias no confirmadas
        cursor.execute("""
            SELECT R.id_registration, S.name, A.name, A.date, R.attendance
            FROM AFI_Registration R
            JOIN Student S ON R.enrollment = S.enrollment
            JOIN AFI A ON R.id_afi = A.id_afi
            WHERE R.attendance = 'No'
        """)
        registros = cursor.fetchall()

        if not registros:
            print("\n✅ No hay asistencias pendientes por confirmar.")
            time.sleep(2)
            return

        print("\n=== Asistencias Pendientes ===")
        for r in registros:
            print(f"ID Registro: {r[0]} | Alumno: {r[1]} | AFI: {r[2]} | Fecha: {r[3]} | Asistencia: {r[4]}")

        id_registro = input("\nIngrese el ID del registro que desea confirmar: ").strip()

        cursor.execute("UPDATE AFI_Registration SET attendance = 'Si' WHERE id_registration = ?", (id_registro,))
        conexion.commit()

        print("\n✅ Asistencia confirmada correctamente.")
    except Exception as e:
        print(f"\n❌ Error al confirmar asistencia: {e}")
    finally:
        conexion.close()
    time.sleep(2)


# ==========================
# FUNCIÓN PRINCIPAL
# ==========================
def main():
    cls()
    print("Inicializando base de datos...")
    time.sleep(1)
    inicializar_db()
    print("\nSistema AFIS listo para usarse.")
    time.sleep(2)
    menu_principal()

if __name__ == "__main__":
    main()
