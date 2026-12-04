
import pytest

from practica_pytest.carrito import Carrito



# FIXTURE 1: preparar un carrito vacío
@pytest.fixture
def carrito_vacio():

    return Carrito()


# FIXTURE 2: preparar un carrito con dos productos
@pytest.fixture
def carrito_con_dos_productos():

    carrito = Carrito()

    carrito.agregar("Concentrado", 100000, 2)

    carrito.agregar("Pelota", 15000, 1)

    return carrito

# EJERCICIO DE APROPIACIÓN 4.2
@pytest.fixture
def carrito_con_descuento_pendiente ():
    
    carrito = Carrito()
    
    carrito.agregar("Zapatillas", 80000, 1)
    
    return carrito


