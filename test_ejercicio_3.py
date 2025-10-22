"""
Pruebas unitarias para la fábrica de contadores (closure).
"""

from ejercicio_3 import crear_contador


def test_contador_unico():
    """
    Prueba que un solo contador incrementa correctamente en llamadas sucesivas.
    """
    mi_contador = crear_contador()
    assert mi_contador() == 1
    assert mi_contador() == 2
    assert mi_contador() == 3


def test_contadores_independientes():
    """
    Prueba que dos contadores creados por la fábrica
    mantienen estados (conteos) independientes.
    """
    contador_a = crear_contador()
    contador_b = crear_contador()

    # Incrementar contador_a dos veces
    assert contador_a() == 1
    assert contador_a() == 2

    # Incrementar contador_b una vez
    # Debe empezar en 1, probando su independencia de A
    assert contador_b() == 1

    # Incrementar contador_a de nuevo
    # Debe continuar desde 2, probando que mantuvo su estado
    assert contador_a() == 3
