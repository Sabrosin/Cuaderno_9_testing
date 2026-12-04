
import pytest

from app_practica_pytest.descuentos import aplicar_descuento


# PRUEBA 1: descuento del 10 %
def test_descuento_del_10_por_ciento():

    resultado = aplicar_descuento(100000, 10)

    assert resultado == 90000


# PRUEBA 2: descuento del 25 %
def test_descuento_del_25_por_ciento():

    resultado = aplicar_descuento(80000, 25)

    assert resultado == 60000


# PRUEBA 3: sin descuento
def test_sin_descuento_deja_el_precio_igual():

    resultado = aplicar_descuento(50000, 0)

    assert resultado == 50000


# PRUEBA 4: descuento del 100 %
def test_descuento_total_deja_el_precio_en_cero():

    resultado = aplicar_descuento(50000, 100)

    assert resultado == 0


# PRUEBA 5: rechazar un precio negativo
def test_precio_negativo_es_rechazado():

    with pytest.raises(ValueError):
        aplicar_descuento(-1, 10)


# PRUEBA 6: rechazar un porcentaje superior al 100 %
def test_porcentaje_mayor_a_100_es_rechazado():

    with pytest.raises(ValueError, match="entre 0 y 100"):
        aplicar_descuento(50000, 150)


# EJERCICIO DE APROPIACIÓN 2.1
def test_precio_cero_da_cero():

    # 1. PREPARAR
    precio = 0
    porcentaje = 10

    # 2. ACTUAR
    resultado = aplicar_descuento(precio, porcentaje)

    # 3. AFIRMAR
    assert resultado == 0
    
#  EJERCICIO DE APROPIACION 2.2

def test_precio_negativo():
    
    with pytest.raises(ValueError, match="negativo"):
        aplicar_descuento (-2, 10)
        
        