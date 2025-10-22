"""
Pruebas unitarias para la función de análisis de texto con comprehensions.
"""

from ejercicio_8 import analizar_texto_con_comprehensions


def test_analisis_texto_ejemplo():
    """
    Prueba el análisis con un texto estándar que mezcla palabras
    cortas, largas y puntuación.
    """
    texto = (
        "Hola mundo. Este es un texto de prueba. "
        "Contiene palabras como funcional y desarrollador."
    )

    # Palabras > 5 letras:
    # mundo (ignora punto) -> MUNDO: 5 (Oops, es 5, no > 5)
    # prueba (ignora punto) -> PRUEBA: 6
    # Contiene -> CONTIENE: 8
    # palabras -> PALABRAS: 8
    # funcional -> FUNCIONAL: 9
    # desarrollador (ignora punto) -> DESARROLLADOR: 13

    esperado = {
        "PRUEBA": 6,
        "CONTIENE": 8,
        "PALABRAS": 8,
        "FUNCIONAL": 9,
        "DESARROLLADOR": 13,
    }
    assert analizar_texto_con_comprehensions(texto) == esperado


def test_analisis_texto_vacio():
    """
    Prueba que la función maneja correctamente un string vacío.
    """
    assert analizar_texto_con_comprehensions("") == {}


def test_analisis_sin_palabras_largas():
    """
    Prueba un texto que no contiene ninguna palabra que cumpla
    la condición (len > 5).
    """
    texto = "Hola, soy un pez. Yo nado."
    assert analizar_texto_con_comprehensions(texto) == {}


def test_analisis_con_duplicados():
    """
    Prueba qué pasa si la misma palabra larga aparece varias veces.
    El diccionario resultante solo la contendrá una vez (como clave única).
    """
    texto = "Esto es funcional y funcional es genial."

    # funcional -> FUNCIONAL: 9
    # funcional -> FUNCIONAL: 9 (se sobrescribe en el dict, queda igual)
    # genial -> GENIAL: 6

    esperado = {"FUNCIONAL": 9, "GENIAL": 6}
    assert analizar_texto_con_comprehensions(texto) == esperado
