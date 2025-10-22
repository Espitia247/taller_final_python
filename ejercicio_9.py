"""
Módulo para demostrar el uso de functools.reduce para
acumular valores en una lista.
"""

from functools import reduce
from typing import List


def sumar_lista(numeros: List[int | float]) -> int | float:
    """
    Calcula la suma total de una lista de números usando reduce.

    Args:
        numeros (List[int | float]): La lista de números a sumar.

    Returns:
        int | float: La suma total. Devuelve 0 si la lista está vacía.
    """
    if not numeros:
        return 0

    # 1. La lambda: `lambda acumulador, elemento: acumulador + elemento`
    #    - acumulador: El valor que se lleva (ej: la suma hasta ahora).
    #    - elemento: El ítem actual de la lista.
    #    - expresión: El nuevo valor del acumulador.
    #
    # 2. reduce(funcion, iterable)
    #    - reduce aplica la lambda así:
    #      Paso 1: acumulador=1, elemento=2 -> retorna 3
    #      Paso 2: acumulador=3, elemento=3 -> retorna 6
    #      Paso 3: acumulador=6, elemento=4 -> retorna 10
    #      Paso 4: acumulador=10, elemento=5 -> retorna 15

    suma_total = reduce(lambda acc, el: acc + el, numeros)
    return suma_total


def concatenar_strings(textos: List[str]) -> str:
    """
    Concatena una lista de strings en una sola frase usando reduce.

    Args:
        textos (List[str]): La lista de strings.

    Returns:
        str: El string concatenado. Devuelve "" si la lista está vacía.
    """
    if not textos:
        return ""

    # La lógica es idéntica a la suma, pero el operador '+'
    # significa concatenación para strings.
    frase_completa = reduce(lambda acc, el: acc + el, textos)
    return frase_completa


def main():
    """
    Función principal para demostrar reduce.
    """
    lista_numeros = [1, 2, 3, 4, 5]
    lista_strings = ["Hola", " ", "SENA", "!"]

    print("--- Demostración de functools.reduce ---")

    # 1. Sumatoria
    suma = sumar_lista(lista_numeros)
    print(f"Lista de números: {lista_numeros}")
    print(f"Suma total: {suma}")

    # 2. Concatenación
    frase = concatenar_strings(lista_strings)
    print(f"\nLista de strings: {lista_strings}")
    print(f"Frase concatenada: {frase}")


if __name__ == "__main__":
    main()
