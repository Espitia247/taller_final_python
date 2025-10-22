"""
Módulo para demostrar la recursividad explorando
estructuras de datos anidadas (listas, tuplas, dicts).
"""

from typing import Any


def explorar_estructura(elemento: Any, profundidad: int = 1) -> None:
    """
    Explora recursivamente una estructura de datos e imprime
    los valores no-iterables junto con su profundidad.

    Args:
        elemento (Any): La estructura de datos (lista, dict, tupla)
                        o el valor simple (int, str, float) a explorar.
        profundidad (int, optional): El nivel actual de anidación.
                                     Default es 1.
    """

    # --- Casos Recursivos (si el elemento es un contenedor) ---

    # 1. Si es una Lista o Tupla
    if isinstance(elemento, (list, tuple)):
        for item in elemento:
            # Comprobamos el tipo del HIJO
            if isinstance(item, (list, tuple, dict)):
                # Si el HIJO es un contenedor, recursión con +1
                explorar_estructura(item, profundidad + 1)
            else:
                # Si el HIJO es un valor, se imprime con la profundidad actual
                print(f"Valor: {item}, Profundidad: {profundidad}")

    # 2. Si es un Diccionario
    elif isinstance(elemento, dict):
        for value in elemento.values():
            # Comprobamos el tipo del VALOR
            if isinstance(value, (list, tuple, dict)):
                # Si el VALOR es un contenedor, recursión con +1
                explorar_estructura(value, profundidad + 1)
            else:
                # Si el VALOR es simple, se imprime con la profundidad actual
                print(f"Valor: {value}, Profundidad: {profundidad}")

    # --- Caso Base ---
    # Si el 'elemento' inicial NO era lista, tupla o dict
    else:
        print(f"Valor: {elemento}, Profundidad: {profundidad}")


def main():
    """
    Función principal para demostrar la exploración recursiva.
    """
    estructura_ejemplo = [
        1,
        [2, 3],
        ("a", "b"),
        {"id": "001", "datos": [4, {"valor": 5}]},
    ]

    print("--- Demostración de Exploración Recursiva ---")
    print(f"Explorando la estructura: {estructura_ejemplo}\n")

    # Salida esperada según el taller:
    # 1 (prof 1), 2 (prof 2), 3 (prof 2), a (prof 1), b (prof 1)
    # 001 (prof 1), 4 (prof 2), 5 (prof 3)
    explorar_estructura(estructura_ejemplo)


if __name__ == "__main__":
    main()
