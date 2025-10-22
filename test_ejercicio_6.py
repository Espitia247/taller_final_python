"""
Pruebas unitarias para la función de procesamiento con map y lambda.
"""

from ejercicio_6 import aplicar_descuento_10


def test_aplicar_descuento_lista_normal():
    """
    Prueba la función de descuento con una lista estándar de productos.
    """
    productos = [
        {"nombre": "Camisa", "precio": 50000},
        {"nombre": "Pantalón", "precio": 80000},
        {"nombre": "Zapatos", "precio": 120000},
    ]

    # 50000 * 0.9 = 45000.0
    # 80000 * 0.9 = 72000.0
    # 120000 * 0.9 = 108000.0
    esperado = [45000.0, 72000.0, 108000.0]

    assert aplicar_descuento_10(productos) == esperado


def test_aplicar_descuento_lista_vacia():
    """
    Prueba que la función maneja correctamente una lista vacía.
    """
    assert aplicar_descuento_10([]) == []


def test_aplicar_descuento_un_elemento():
    """
    Prueba la función con un solo producto.
    """
    productos = [{"nombre": "Gorra", "precio": 10000}]
    esperado = [9000.0]
    assert aplicar_descuento_10(productos) == esperado


def test_aplicar_descuento_precio_cero():
    """
    Prueba que maneja correctamente un precio de 0.
    """
    productos = [{"nombre": "Gratis", "precio": 0}]
    esperado = [0.0]
    assert aplicar_descuento_10(productos) == esperado
