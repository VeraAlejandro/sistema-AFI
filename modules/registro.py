import time
from modules.utilidades import ejecutar_script, ejecutar_consulta, cls
from modules.conexion import obtener_conexion


# ==========================================
# FUNCIÓN PARA REGISTRAR ALUMNOS
# ==========================================
def registrar_alumno():
    print("\n=== Registro de Alumno ===")
    nombre = input("Nombre completo: ").strip()
    matricula = input("Matrícula (número de control): ").strip()
    correo = input("Correo institucional: ").strip()

    # Carreras válidas
    carreras_validas = ["LTI", "ADMINISTRACION DE EMPRESAS", "CONTADURIA PUBLICA"]

    # Pedir carrera hasta que escriba una válida
    while True:
        carrera_nombre = input("Nombre de la carrera (LTI / ADMINISTRACION DE EMPRESAS / CONTADURIA PUBLICA): ").strip().upper()
        if carrera_nombre in carreras_validas:
            break
        print("\n❌ Carrera no válida. Debe escribir exactamente una de las siguientes:")
        for c in carreras_validas:
            print(f"  - {c}")
        time.sleep(2)

    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()

        # Buscar el ID de la carrera
        cursor.execute("SELECT id_career FROM Career WHERE UPPER(name) = ?", (carrera_nombre,))
        carrera = cursor.fetchone()

        if not carrera:
            print("\n❌ No se encontró esa carrera en la base de datos.")
            time.sleep(2)
            return

        id_carrera = carrera[0]

        # Insertar el alumno con los parámetros correctos
        parametros = (matricula, nombre, correo, id_carrera)
        ejecutar_script("insert_student.sql", parametros)

        print("\n✅ Alumno registrado exitosamente.")
        time.sleep(2)

    except Exception as e:
        print(f"\n❌ Error al registrar alumno: {e}")
        time.sleep(3)
    finally:
        conexion.close()


# ==========================================
# FUNCIÓN PARA REGISTRAR ADMINISTRADORES
# ==========================================
def registrar_admin():
    print("\n=== Registro de Administrador ===")
    nombre = input("Nombre completo: ").strip()
    usuario = input("Nombre de usuario: ").strip()
    contraseña = input("Contraseña: ").strip()

    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()

        # Verificar si el usuario ya existe
        cursor.execute("SELECT username FROM Administrator WHERE username = ?", (usuario,))
        existente = cursor.fetchone()

        if existente:
            print("\n⚠️ El nombre de usuario ya está en uso. Intente con otro.")
            time.sleep(2)
            return

        # Insertar administrador
        parametros = (nombre, usuario, contraseña)
        ejecutar_script("insert_admin.sql", parametros)

        print("\n✅ Administrador registrado exitosamente.")
        time.sleep(2)

    except Exception as e:
        print(f"\n❌ Error al registrar administrador: {e}")
        time.sleep(3)
    finally:
        conexion.close()


# ==========================================
# FUNCIÓN PARA LOGIN DE ALUMNOS
# ==========================================
def login_alumno():
    cls()
    print("=== Iniciar Sesión - Alumno ===")
    matricula = input("Matrícula: ").strip()
    correo = input("Correo institucional: ").strip()

    try:
        resultado = ejecutar_consulta("buscar_student.sql", (matricula, correo))
        if resultado:
            alumno = resultado[0]
            print(f"\n🎓 Bienvenido {alumno[1]} (Matrícula: {alumno[0]})")
            time.sleep(2)
            return alumno
        else:
            print("\n❌ Matrícula o correo incorrectos. Intente nuevamente.")
            time.sleep(2)
            return None
    except Exception as e:
        print(f"\n⚠️ Error al iniciar sesión: {e}")
        time.sleep(2)
        return None


# ==========================================
# FUNCIÓN PARA LOGIN DE ADMINISTRADORES
# ==========================================
def login_admin():
    cls()
    print("=== Iniciar Sesión - Administrador ===")
    usuario = input("Usuario: ").strip()
    password = input("Contraseña: ").strip()

    try:
        resultado = ejecutar_consulta("buscar_admin.sql", (usuario, password))
        if resultado:
            admin = resultado[0]
            print(f"\n🧑‍💼 Bienvenido {admin[1]} (Administrador)")
            time.sleep(2)
            return admin
        else:
            print("\n❌ Usuario o contraseña incorrectos.")
            time.sleep(2)
            return None
    except Exception as e:
        print(f"\n⚠️ Error al iniciar sesión: {e}")
        time.sleep(2)
        return None
