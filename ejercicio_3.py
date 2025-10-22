"""
Módulo que implementa una fábrica de contadores usando closures
y el scope 'enclosing'.
"""

from typing import Callable


def crear_contador() -> Callable[[], int]:
    """
    Crea y devuelve una función (closure) que actúa como un contador.

    Cada vez que la función devuelta es llamada, incrementa
    su propio contador interno (definido en este scope 'enclosing')
    y lo devuelve.

    Returns:
        Callable[[], int]: Una función 'incrementar' que no toma
                           argumentos y devuelve un entero (el conteo).
    """
    # 1. Variable inicializada en el scope de la "fábrica"
    conteo: int = 0

    def incrementar() -> int:
        """
        Incrementa el contador 'conteo' del scope enclosing y lo devuelve.

        Utiliza 'nonlocal' para modificar la variable 'conteo'
        definida en 'crear_contador'.

        Returns:
            int: El valor actualizado del contador.
        """
        # 2. 'nonlocal' le dice a Python que 'conteo' no es local
        # de esta función, sino de la función externa.
        nonlocal conteo
        conteo += 1
        return conteo

    # 3. La fábrica devuelve la función interna
    return incrementar


def main():
    """
    Función principal para demostrar la independencia de los contadores.
    """
    print("--- Demostración de Contadores Independientes (Closures) ---")

    # 4. Creamos dos contadores. Cada uno "recuerda" su propio 'conteo'.
    contador_a = crear_contador()
    contador_b = crear_contador()

    print("Llamadas al Contador A:")
    print(f"Llamada 1 (A): {contador_a()}")  # Output: 1
    print(f"Llamada 2 (A): {contador_a()}")  # Output: 2

    print("\nLlamadas al Contador B:")
    # Esta llamada demuestra que contador_b es independiente
    print(f"Llamada 1 (B): {contador_b()}")  # Output: 1

    print("\nLlamada adicional al Contador A:")
    # Esta llamada demuestra que contador_a sigue su propio conteo
    print(f"Llamada 3 (A): {contador_a()}")  # Output: 3


if __name__ == "__main__":
    main()
