"""
Pruebas unitarias para el validador de datos genérico
y sus funciones de validación de ejemplo.
"""

from ejercicio_4 import aplicar_validador, es_email_valido, es_mayor_a_10

# --- Pruebas para los validadores ---


def test_es_email_valido():
    """Prueba el validador de emails."""
    assert es_email_valido("valido@correo.com")
    assert es_email_valido("valido.con.puntos@dominio.co")
    assert not es_email_valido("invalido.com")  # Sin @
    assert not es_email_valido("sin@dominio")  # Sin . en dominio
    assert not es_email_valido("@sinusuario.com")  # Sin usuario
    assert not es_email_valido(12345)  # Tipo incorrecto


def test_es_mayor_a_10():
    """Prueba el validador de números > 10."""
    assert es_mayor_a_10(11)
    assert es_mayor_a_10(20.5)  # Prueba con float
    assert not es_mayor_a_10(10)  # Caso borde (igual)
    assert not es_mayor_a_10(9)
    assert not es_mayor_a_10(-5)
    assert not es_mayor_a_10("texto")  # Tipo incorrecto


# --- Pruebas para la función de orden superior ---


def test_aplicar_validador_numeros():
    """Prueba aplicar_validador con la lista de números."""
    datos = [5, 11, 9, 20, 10, -5]
    esperado = [11, 20]
    assert aplicar_validador(datos, es_mayor_a_10) == esperado


def test_aplicar_validador_emails():
    """Prueba aplicar_validador con la lista de emails."""
    datos = ["a@b.com", "invalid", "c@d.net", "e@sinpunto"]
    esperado = ["a@b.com", "c@d.net"]
    assert aplicar_validador(datos, es_email_valido) == esperado


def test_aplicar_validador_ninguno_pasa():
    """Prueba el caso donde ningún elemento pasa la validación."""
    datos = [1, 2, 3, 4, 5]
    assert aplicar_validador(datos, es_mayor_a_10) == []


def test_aplicar_validador_lista_vacia():
    """Prueba el caso de una lista de entrada vacía."""
    assert aplicar_validador([], es_mayor_a_10) == []
    assert aplicar_validador([], es_email_valido) == []
