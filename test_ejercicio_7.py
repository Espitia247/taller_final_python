"""
Pruebas unitarias para la función de filtrado con filter y lambda.
"""

from ejercicio_7 import filtrar_estudiantes_aprobados


def test_filtro_lista_mixta():
    """
    Prueba el filtro con una lista de estudiantes aprobados y reprobados.
    """
    estudiantes = [("Ana", 4.5), ("Juan", 2.8), ("Maria", 3.9), ("Carlos", 2.9)]
    esperado = [("Ana", 4.5), ("Maria", 3.9)]
    assert filtrar_estudiantes_aprobados(estudiantes) == esperado


def test_filtro_caso_borde():
    """
    Prueba el caso borde exacto de 3.0.
    """
    estudiantes = [("Luisa", 3.0), ("Pedro", 2.99)]
    esperado = [("Luisa", 3.0)]
    assert filtrar_estudiantes_aprobados(estudiantes) == esperado


def test_filtro_todos_reprobados():
    """
    Prueba que devuelve una lista vacía si nadie aprueba.
    """
    estudiantes = [("Juan", 2.8), ("Carlos", 2.9), ("Pedro", 1.5)]
    assert filtrar_estudiantes_aprobados(estudiantes) == []


def test_filtro_todos_aprobados():
    """
    Prueba que devuelve la lista completa si todos aprueban.
    """
    estudiantes = [("Ana", 4.5), ("Maria", 3.9), ("Luisa", 3.0)]
    # Debe devolver la misma lista (en valor)
    assert filtrar_estudiantes_aprobados(estudiantes) == estudiantes


def test_filtro_lista_vacia():
    """
    Prueba que maneja correctamente una lista vacía.
    """
    assert filtrar_estudiantes_aprobados([]) == []
