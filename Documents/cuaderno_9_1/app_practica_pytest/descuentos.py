
def aplicar_descuento(precio, porcentaje):
    """Devuelve el precio final después de aplicar un descuento en porcentaje."""

    if precio < 0:
        raise ValueError("El precio no puede ser negativo.")

    if not 0 <= porcentaje <= 100:
        raise ValueError("El porcentaje debe estar entre 0 y 100.")

    return round(precio * (1 - porcentaje / 100), 2)

