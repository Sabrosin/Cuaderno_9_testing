def es_correo_valido(texto):
    """Revisión básica: una arroba, algo antes, y un punto después de la arroba."""
    if texto.count("@") != 1:
        return False
    usuario, dominio = texto.split("@")
    return bool(usuario) and "." in dominio and not dominio.startswith(".") and not dominio.endswith(".")


def es_celular_colombiano(texto):
    """10 dígitos, todos números, y empieza por 3 (por ejemplo 3001234567)."""
    return len(texto) == 10 and texto.isdigit() and texto.startswith("3")