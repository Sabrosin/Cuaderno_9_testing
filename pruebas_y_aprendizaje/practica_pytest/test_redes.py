
import pytest

from practica_pytest.redes import (
    hosts_utiles,
    mascara_decimal
)


# PRUEBAS DE CONVERSION DE MASCARAS

@pytest.mark.parametrize(
    "prefijo, esperada",
    [
        (8, "255.0.0.0"),
        (16, "255.255.0.0"),
        (24, "255.255.255.0"),
        (26, "255.255.255.192"),
        (30, "255.255.255.252"),
    ],
)
def test_mascara_decimal(prefijo, esperada):

    assert mascara_decimal(prefijo) == esperada


# PRUEBAS DE CANTIDAD DE EQUIPOS


@pytest.mark.parametrize(
    "prefijo, esperados",
    [
        (24, 254),
        (26, 62),
        (27, 30),
        (30, 2),
        (29, 6),
    ],
    ids=[
        "red /24",
        "red /26",
        "red /27",
        "enlace /30",
        "red /29",
    ],
)
def test_hosts_utiles(prefijo, esperados):

    assert hosts_utiles(prefijo) == esperados


# PRUEBAS DE PREFIJOS FUERA DEL RANGO PERMITIDO

@pytest.mark.parametrize(
    "prefijo",
    [7, 31, 32, -1],
)
def test_hosts_utiles_fuera_de_rango(prefijo):

    with pytest.raises(ValueError):
        hosts_utiles(prefijo)



# EJERCICIO DE APROPIACIÓN 3.2
# Comprobar los extremos permitidos de las máscaras.

@pytest.mark.parametrize(
    "prefijo, esperada",
    [
        (0, "0.0.0.0"),
        (32, "255.255.255.255"),
    ],
    ids=[
        "prefijo minimo 0",
        "prefijo maximo 32",
    ],
)
def test_mascara_decimal_extremos(prefijo, esperada):

    assert mascara_decimal(prefijo) == esperada
