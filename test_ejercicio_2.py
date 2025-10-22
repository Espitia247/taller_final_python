"""
Pruebas unitarias para el generador de perfiles de usuario.
"""

from ejercicio_2 import crear_perfil


def test_perfil_completo():
    """Prueba la creación de un perfil con todos los argumentos."""
    perfil_esperado = (
        "--- Perfil de Usuario ---\n"
        "Nombre: Ana\n"
        "Edad: 28\n"
        "\nHobbies:\n"
        "  1. Leer\n"
        "  2. Programar\n"
        "\nRedes Sociales:\n"
        "  - Twitter: @ana_dev\n"
        "  - Linkedin: /in/anagarcia\n"
    )
    resultado = crear_perfil(
        "Ana", 28,
        "Leer", "Programar",
        twitter="@ana_dev",
        linkedin="/in/anagarcia"
    )
    assert resultado == perfil_esperado

def test_perfil_solo_obligatorios():
    """Prueba la creación de un perfil solo con nombre y edad."""
    perfil_esperado = (
        "--- Perfil de Usuario ---\n"
        "Nombre: Carlos\n"
        "Edad: 45\n"
    )
    resultado = crear_perfil("Carlos", 45)
    assert resultado == perfil_esperado

def test_perfil_con_hobbies():
    """Prueba un perfil que incluye hobbies pero no redes."""
    perfil_esperado = (
        "--- Perfil de Usuario ---\n"
        "Nombre: Luis\n"
        "Edad: 22\n"
        "\nHobbies:\n"
        "  1. Videojuegos\n"
    )
    resultado = crear_perfil("Luis", 22, "Videojuegos")
    assert resultado == perfil_esperado

def test_perfil_con_redes():
    """Prueba un perfil que incluye redes pero no hobbies."""
    perfil_esperado = (
        "--- Perfil de Usuario ---\n"
        "Nombre: Maria\n"
        "Edad: 35\n"
        "\nRedes Sociales:\n"
        "  - Github: /mariag\n"
    )
    resultado = crear_perfil("Maria", 35, github="/mariag")
    assert resultado == perfil_esperado
