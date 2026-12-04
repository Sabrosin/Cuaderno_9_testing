
from app_practica_pytest.descuentos import aplicar_descuento


def test_descuento_del_10_por_ciento():

    # 1. PREPARAR: los datos de la prueba
    precio = 100000
    porcentaje = 10

    # 2. ACTUAR: ejecutar la función
    resultado = aplicar_descuento(precio, porcentaje)

    # 3. AFIRMAR: comparar con el resultado esperado
    assert resultado == 95000
    
    
def test_descuento_del_25_por_ciento():
    # 1. PREPARAR
    precio = 80000
    porcentaje = 25

    # 2. ACTUAR
    resultado = aplicar_descuento(precio, porcentaje)

    # 3. AFIRMAR
    assert resultado == 60000
    

# Pregunta A. ¿Qué ocurre si el archivo se llama descuentos_prueba.py?

# pytest no lo encontrará automáticamente con su configuración habitual, porque el nombre no sigue el patrón test_*.py ni *_test.py.

# Pregunta B. ¿Qué ocurre si la función se llama probar_descuento en lugar de test_descuento?

# Tampoco será reconocida automáticamente como prueba, porque su nombre no comienza por test_.
# Por eso utilizaremos siempre nombres descriptivos que comiencen con test_.