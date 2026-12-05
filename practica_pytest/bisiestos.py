
def es_bisiesto(anio):
    """
    Comprueba si un año es bisiesto.
    """

    if anio % 400 == 0:
        return True

    if anio % 100 == 0:
        return False

    if anio % 4 == 0:
        return True

    return False
