
def calcular_iva(valor, tarifa=0.19):
    """
    Devuelve el valor del IVA, no el total
    del producto con el impuesto incluido.
    """
    if valor < 0:
        raise ValueError("El valor no puede ser negativo.")

    return round(valor * tarifa, 2)
