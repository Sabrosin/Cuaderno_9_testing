
import pytest


# PRUEBA 1: comprobar que un carrito nuevo está vacío
def test_carrito_nuevo_esta_vacio(carrito_vacio):

    assert carrito_vacio.total() == 0

    assert carrito_vacio.unidades() == 0


# PRUEBA 2: agregar productos y comprobar las unidades
def test_agregar_suma_unidades(carrito_vacio):

    carrito_vacio.agregar("Pelota", 15000, 3)

    assert carrito_vacio.unidades() == 3

    assert carrito_vacio.total() == 45000


# PRUEBA 3: comprobar que se acumulan las cantidades
def test_agregar_el_mismo_producto_acumula(carrito_con_dos_productos):

    carrito_con_dos_productos.agregar("Pelota", 15000, 2)

    assert carrito_con_dos_productos.unidades() == 5


# PRUEBA 4: comprobar el total de dos productos
def test_total_con_dos_productos(carrito_con_dos_productos):

    assert carrito_con_dos_productos.total() == 215000


# PRUEBA 5: eliminar un producto
def test_quitar_producto(carrito_con_dos_productos):

    carrito_con_dos_productos.quitar("Concentrado")

    assert carrito_con_dos_productos.total() == 15000


# PRUEBA 6: intentar quitar un producto inexistente
def test_quitar_producto_inexistente_no_falla(carrito_vacio):

    carrito_vacio.quitar("Nada")

    assert carrito_vacio.unidades() == 0


# PRUEBA 7, 8 y 9: comprobar cantidades inválidas
@pytest.mark.parametrize(
    "cantidad",
    [0, -1, -10]
)
def test_cantidad_invalida(carrito_vacio, cantidad):

    with pytest.raises(ValueError):

        carrito_vacio.agregar("Pelota", 15000, cantidad)


# EJERCICIO DE APROPIACIÓN 4.1
def test_carrito_grande_tiene_el_total_esperado (carrito_vacio):
    
    # agregar 10 productos 
    
    for i in range(1, 11):
        precio = i * 1000
        carrito_vacio.agregar(f"Producto {i}", precio, 1)

    assert carrito_vacio.unidades() == 10
    assert carrito_vacio.total() == 55000
    
    
#   EJERCICIO DE APROPIACIÓN 4.2

# EJERCICIO DE APROPIACIÓN 4.2
def test_carrito_con_descuento_pendiente_tiene_total_esperado(
    carrito_con_descuento_pendiente
):

    assert carrito_con_descuento_pendiente.total() == 80000
