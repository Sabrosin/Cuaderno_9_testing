import pytest

from practica_pytest.validaciones import es_celular_colombiano, es_correo_valido

# @pytest.mark.parametrize: se usa para ejecutar la misma prueba con 
# diferentes entradas y resultados esperados

@pytest.mark.parametrize(
    "correo, esperado",
    [
        ("laura@correo.com", True),
        ("laura.gomez@sena.edu.co", True),
        ("laura@correo", False),       # sin punto en el dominio
        ("laura@@correo.com", False),  # dos arrobas
        ("@correo.com", False),        # sin nombre de usuario
        ("laura.correo.com", False),   # sin arroba
        ("", False),                   # vacío
    ],
)
def test_es_correo_valido(correo, esperado):
    assert es_correo_valido(correo) == esperado


@pytest.mark.parametrize(
    "telefono, esperado",
    [
        ("3001234567", True),
        ("3201234567", True),
        ("300123456", False),    # 9 dígitos
        ("30012345678", False),  # 11 dígitos
        ("2001234567", False),   # no empieza por 3
        ("30012345ab", False),   # letras
    ],
)
def test_es_celular_colombiano(telefono, esperado):
    assert es_celular_colombiano(telefono) == esperado