"""
Pruebas unitarias para la función de exploración recursiva.

Usamos el fixture 'capsys' de pytest para capturar la
salida estándar (lo que se imprime en consola).
"""

from ejercicio_10 import explorar_estructura


def test_explorar_lista_simple(capsys):
    """Prueba una lista plana (profundidad 1)."""
    explorar_estructura([1, "hola", 3.0])

    # capsys.readouterr() lee lo que se capturó
    captured = capsys.readouterr()

    # Verificamos que la salida (captured.out) contenga los strings esperados
    assert "Valor: 1, Profundidad: 1" in captured.out
    assert "Valor: hola, Profundidad: 1" in captured.out
    assert "Valor: 3.0, Profundidad: 1" in captured.out


def test_explorar_lista_anidada(capsys):
    """Prueba la estructura del ejemplo: [1, [2, 3], {"a": 4}]"""
    estructura = [1, [2, 3], {"a": 4}]
    explorar_estructura(estructura)

    captured = capsys.readouterr()

    # Nivel 1
    assert "Valor: 1, Profundidad: 1" in captured.out

    # Nivel 2 (dentro de la lista)
    assert "Valor: 2, Profundidad: 2" in captured.out
    assert "Valor: 3, Profundidad: 2" in captured.out

    # Nivel 2 (dentro del dict)
    assert "Valor: 4, Profundidad: 2" in captured.out


def test_explorar_estructura_compleja(capsys):
    """Prueba una mezcla más profunda de dicts y listas."""
    estructura = {"data": [10, {"items": ("a", "b")}]}
    explorar_estructura(estructura)

    captured = capsys.readouterr()

    # Nivel 2 (valor 10 dentro de la lista 'data')
    assert "Valor: 10, Profundidad: 2" in captured.out

    # Nivel 3 (valores 'a' y 'b' dentro de la tupla 'items')
    assert "Valor: a, Profundidad: 4" in captured.out
    assert "Valor: b, Profundidad: 4" in captured.out


def test_explorar_elemento_simple(capsys):
    """Prueba qué pasa si se le pasa un valor simple."""
    explorar_estructura("Valor Simple")
    captured = capsys.readouterr()
    assert "Valor: Valor Simple, Profundidad: 1" in captured.out


def test_explorar_lista_vacia(capsys):
    """Prueba que no imprime nada si la lista está vacía."""
    explorar_estructura([])
    captured = capsys.readouterr()
    assert captured.out == ""
