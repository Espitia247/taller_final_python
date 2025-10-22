"""
Pruebas unitarias para las funciones que usan functools.reduce.
"""

from ejercicio_9 import concatenar_strings, sumar_lista

# --- Pruebas para sumar_lista ---


def test_sumar_lista():
    """Prueba la suma de una lista estándar de enteros."""
    assert sumar_lista([1, 2, 3, 4, 5]) == 15


def test_sumar_lista_con_floats():
    """Prueba la suma con números flotantes."""
    assert sumar_lista([1.5, 2.5, 10.0]) == 14.0


def test_sumar_lista_un_elemento():
    """Prueba la suma con un solo elemento."""
    assert sumar_lista([10]) == 10


def test_sumar_lista_vacia():
    """Prueba que devuelve 0 si la lista está vacía."""
    assert sumar_lista([]) == 0


# --- Pruebas para concatenar_strings ---


def test_concatenar_strings():
    """Prueba la concatenación de strings."""
    assert concatenar_strings(["Hola", " ", "SENA", "!"]) == "Hola SENA!"


def test_concatenar_strings_lista_vacia():
    """Prueba que devuelve un string vacío si la lista está vacía."""
    assert concatenar_strings([]) == ""


def test_concatenar_strings_un_elemento():
    """Prueba la concatenación con un solo elemento."""
    assert concatenar_strings(["Python"]) == "Python"
