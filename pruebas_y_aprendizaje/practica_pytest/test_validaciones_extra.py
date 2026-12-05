
import pytest

from practica_pytest.validaciones import es_celular_colombiano


@pytest.mark.parametrize(
    "telefono, esperado",
    [
        ("3999999999", True),
        ("3000000000", True),
        ("", False),
        ("300 123 4567", False),
        ("+573001234567", False),
    ],
    ids=[
        "celular valido terminado en 9999",
        "celular valido iniciado en 300",
        "telefono vacio",
        "telefono con espacios",
        "telefono con indicativo",
    ],
)
def test_celulares_adicionales(telefono, esperado):

    assert es_celular_colombiano(telefono) == esperado
