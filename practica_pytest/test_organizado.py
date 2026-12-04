
import pytest

from practica_pytest.descuentos import aplicar_descuento


@pytest.mark.lento
def test_prueba_marcada_como_lenta():
    assert aplicar_descuento(100, 50) == 50


@pytest.mark.skip(reason="La función de IVA aún no está escrita")
def test_iva_pendiente():
    assert False


@pytest.mark.xfail(
    reason="Pendiente revisar el redondeo de porcentajes decimales"
)
def test_descuento_con_decimales():
    assert aplicar_descuento(100, 33.333) == 66.66
