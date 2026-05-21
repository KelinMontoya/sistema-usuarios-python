from app.usuarios.validaciones import validar_nombre, validar_edad

# Lista global de usuarios
usuarios = []


def registrar_usuario():
    """
    Registrar nuevo usuario
    """

    try:
        nombre = input("Ingrese el nombre: ")
        validar_nombre(nombre)

        edad = int(input("Ingrese la edad: "))
        validar_edad(edad)

        usuario = {
            "nombre": nombre,
            "edad": edad
        }

        usuarios.append(usuario)

        print("Usuario registrado correctamente")

    except ValueError as error:
        print(f"Error: {error}")


def listar_usuarios():
    """
    Mostrar usuarios registrados
    """

    if not usuarios:
        print("No hay usuarios registrados")
        return

    print("\n=== LISTA DE USUARIOS ===")

    for i, usuario in enumerate(usuarios, start=1):
        print(f"{i}. {usuario['nombre']} - {usuario['edad']} años")


def buscar_usuario():
    """
    Buscar usuario por nombre
    """

    nombre = input("Ingrese el nombre a buscar: ")

    encontrado = False

    for usuario in usuarios:
        if usuario["nombre"].lower() == nombre.lower():
            print("Usuario encontrado:")
            print(usuario)
            encontrado = True

    if not encontrado:
        print("Usuario no encontrado")
        