"""
Módulo para demostrar el procesamiento de datos funcionales
usando map() y lambda para aplicar descuentos.
"""

from typing import Any, Dict, List

# Definimos el tipo para ser más claros en los type hints
Producto = Dict[str, Any]
ListaProductos = List[Producto]


def aplicar_descuento_10(productos: ListaProductos) -> List[float]:
    """
    Toma una lista de productos y devuelve una nueva lista
    solo con los precios, aplicando un 10% de descuento.

    Utiliza map() para la transformación y lambda para la lógica.

    Args:
        productos (ListaProductos): La lista de diccionarios de productos.
                                    Ej: [{"nombre": "Camisa", "precio": 50000}, ...]

    Returns:
        List[float]: Una nueva lista que contiene solo los precios con
                     el descuento aplicado.
    """
    # 1. La lambda: `lambda p: p["precio"] * 0.90`
    #    - p: Es el argumento, representa cada elemento (producto) de la lista.
    #    - p["precio"] * 0.90: Es la expresión que se retorna (el precio con 10% off).
    #
    # 2. map(funcion, iterable)
    #    - map aplica la lambda a cada 'producto' en la lista 'productos'.
    #
    # 3. list(...)
    #    - map devuelve un "iterador map", lo convertimos a lista para verlo.

    precios_con_descuento = list(map(lambda p: p["precio"] * 0.90, productos))

    return precios_con_descuento


def main():
    """
    Función principal para demostrar el uso de map y lambda.
    """
    productos: ListaProductos = [
        {"nombre": "Camisa", "precio": 50000},
        {"nombre": "Pantalón", "precio": 80000},
        {"nombre": "Zapatos", "precio": 120000},
        {"nombre": "Corbata", "precio": 30000},
    ]

    print("--- Demostración de map() y lambda ---")
    print(f"Lista de productos original:\n{productos}")

    precios_finales = aplicar_descuento_10(productos)

    print(f"\nLista de precios (con 10% descuento):\n{precios_finales}")


if __name__ == "__main__":
    main()
