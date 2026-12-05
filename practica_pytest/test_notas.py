
import pytest

from practica_pytest.clasificaciones import clasificar_nota


@pytest.mark.parametrize(
    "nota, esperado",
    [
        (2.9, "No aprobado"),
        (3.0, "Aprobado"),
        (3.1, "Aprobado"),
        (5.0, "Aprobado"),
        (0.0, "No aprobado"),
    ],
    ids=[
        "nota_inferior_a_tres",
        "nota_minima_para_aprobar",
        "nota_superior_a_tres",
        "nota_maxima",
        "nota_minima",
    ],
)
def test_clasificar_nota(nota, esperado):
    assert clasificar_nota(nota) == esperado
