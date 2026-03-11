import random

# -----------------------------
# FUNCIONES
# -----------------------------

def registrar_usuario(usuarios):

    correo = input("Ingrese correo: ")
    password = input("Ingrese password: ")

    usuarios[correo] = password

    print("Usuario registrado correctamente\n")


def login(usuarios):

    intentos = 3

    while intentos > 0:

        correo = input("Correo: ")
        password = input("Password: ")

        if correo in usuarios and usuarios[correo] == password:
            print("Login exitoso")
            return True
        else:
            intentos -= 1
            print("Credenciales incorrectas. Intentos restantes:", intentos)

    print("Cuenta bloqueada temporalmente")
    return False


def promedio(lista):

    return sum(lista) / len(lista)


def ordenar_por_consumo(usuarios_servicio):

    n = len(usuarios_servicio)

    for i in range(n):
        for j in range(0, n-i-1):

            prom1 = promedio(usuarios_servicio[j]["consumoEnergetico"])
            prom2 = promedio(usuarios_servicio[j+1]["consumoEnergetico"])

            if prom1 > prom2:

                temp = usuarios_servicio[j]
                usuarios_servicio[j] = usuarios_servicio[j+1]
                usuarios_servicio[j+1] = temp

    return usuarios_servicio


def mostrar_usuarios(lista):

    for u in lista:

        prom = promedio(u["consumoEnergetico"])

        print("ID:", u["id"])
        print("Nombre:", u["nombre"])
        print("Documento:", u["documento"])
        print("Estrato:", u["estrato"])
        print("Consumo promedio:", round(prom,2), "KWH")
        print("Estado:", u["estado"])
        print("----------------------")


def menu(usuarios_servicio):

    while True:

        print("\n1. Gestionar usuarios del servicio")
        print("2. Salir")

        op = input("Opción: ")

        if op == "1":

            lista = ordenar_por_consumo(usuarios_servicio)
            mostrar_usuarios(lista)

        elif op == "2":

            print("Saliendo del sistema")
            break

        else:

            print("Opción inválida")


def crear_usuarios_servicio():

    lista = []

    for i in range(10):

        consumos = []

        for j in range(30):
            consumos.append(random.randint(100,500))

        usuario = {
            "id": i+1,
            "nombre": "Usuario_" + str(i+1),
            "documento": 1000+i,
            "estrato": random.randint(1,6),
            "consumoEnergetico": consumos,
            "estado": "ACTIVO"
        }

        lista.append(usuario)

    return lista


# -----------------------------
# PROGRAMA PRINCIPAL
# -----------------------------

usuarios = {}

registrar_usuario(usuarios)

usuarios_servicio = crear_usuarios_servicio()

if login(usuarios):

    menu(usuarios_servicio)