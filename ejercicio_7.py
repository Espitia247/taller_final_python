"""
Módulo para demostrar el filtrado de datos funcionales
usando filter() y lambda para seleccionar estudiantes aprobados.
"""

from typing import List, Tuple

# Definimos tipos para mayor claridad
Estudiante = Tuple[str, float]
ListaEstudiantes = List[Estudiante]


def filtrar_estudiantes_aprobados(estudiantes: ListaEstudiantes) -> ListaEstudiantes:
    """
    Toma una lista de tuplas de estudiantes (nombre, nota) y
    devuelve una nueva lista solo con los que aprobaron (nota >= 3.0).

    Utiliza filter() para la selección y lambda para la lógica condicional.

    Args:
        estudiantes (ListaEstudiantes): La lista de tuplas de estudiantes.
                                      Ej: [("Ana", 4.5), ...]

    Returns:
        ListaEstudiantes: Una nueva lista que contiene solo las tuplas
                          de los estudiantes que aprobaron.
    """
    # 1. La lambda: `lambda est: est[1] >= 3.0`
    #    - est: Es el argumento, representa cada elemento (tupla) de la lista.
    #    - est[1] >= 3.0: Es la expresión booleana (la condición).
    #                     (est[1] es la nota).
    #
    # 2. filter(funcion_condicion, iterable)
    #    - filter aplica la lambda a cada 'estudiante' y se queda
    #      solo con aquellos donde la lambda devolvió True.
    #
    # 3. list(...)
    #    - filter devuelve un "iterador filter", lo convertimos a lista.

    aprobados = list(filter(lambda est: est[1] >= 3.0, estudiantes))

    return aprobados


def main():
    """
    Función principal para demostrar el uso de filter y lambda.
    """
    estudiantes: ListaEstudiantes = [
        ("Ana", 4.5),
        ("Juan", 2.8),
        ("Maria", 3.9),
        ("Carlos", 2.9),
        ("Luisa", 3.0),  # Caso borde
    ]

    print("--- Demostración de filter() y lambda ---")
    print(f"Lista de estudiantes original:\n{estudiantes}")

    estudiantes_aprobados = filtrar_estudiantes_aprobados(estudiantes)

    print(f"\nLista de estudiantes aprobados (>= 3.0):\n{estudiantes_aprobados}")


if __name__ == "__main__":
    main()
