
def mascara_decimal(prefijo):
    """
    Convierte un prefijo de red en una máscara decimal.
    Ejemplo: 24 devuelve 255.255.255.0
    """

    if not 0 <= prefijo <= 32:
        raise ValueError("El prefijo debe estar entre 0 y 32.")

    bits = "1" * prefijo + "0" * (32 - prefijo)
    
    #11111111 11111111 11111111 00000000

    return ".".join(
        str(int(bits[i:i + 8], 2))
        for i in range(0, 32, 8)
    )


def hosts_utiles(prefijo):
    """
    Calcula la cantidad de equipos útiles de una red.
    """

    if not 8 <= prefijo <= 30:
        raise ValueError(
            "Para esta calculadora el prefijo debe estar entre 8 y 30."
        )

    return 2 ** (32 - prefijo) - 2
