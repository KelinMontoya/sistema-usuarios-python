def validar_nombre(nombre):
    """
    Valida que el nombre no esté vacío
    """

    if not nombre.strip():
        raise ValueError("El nombre no puede estar vacío")


def validar_edad(edad):
    """
    Valida que la edad sea válida
    """

    if edad <= 0:
        raise ValueError("La edad debe ser mayor que cero")
    