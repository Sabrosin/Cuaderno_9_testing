
import pytest

from practica_pytest.bisiestos import es_bisiesto


@pytest.mark.parametrize(
    "anio, esperado",
    [
        (2000, True),
        (1900, False),
        (2024, True),
        (2023, False),
        (2100, False),
    ],
    ids=[
        "divisible_por_400",
        "divisible_por_100",
        "divisible_por_4",
        "no_divisible_por_4",
        "siglo_no_bisiesto",
    ],
)
def test_es_bisiesto(anio, esperado):
    assert es_bisiesto(anio) == esperado
