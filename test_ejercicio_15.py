"""
Pruebas unitarias para el Mini Sistema de Biblioteca (Ejercicio 15).
"""


import pytest

from ejercicio_15 import (
    buscar_libro,
    cargar_datos,
    devolver_libro,
    encontrar_libro,
    guardar_datos,
    prestar_libro,
    ver_libros_prestados,
)


@pytest.fixture
def biblioteca_prueba(tmp_path):
    """
    Fixture que crea un archivo biblioteca.json temporal y
    lo "siembra" (seeds) con datos de prueba antes de cada test.

    Devuelve la ruta al archivo y los datos cargados.
    """
    archivo_json = tmp_path / "test_biblioteca.json"
    datos_iniciales = [
        {"libro_id": "001", "titulo": "Cien Años de Soledad", "prestado_a": None},
        {"libro_id": "002", "titulo": "Python para Dummies", "prestado_a": "Ana"},
        {"libro_id": "003", "titulo": "Clean Code (Python)", "prestado_a": None},
    ]

    # Guardamos los datos iniciales
    guardar_datos(datos_iniciales, archivo_json)

    # Devolvemos la ruta y los datos para que los tests los usen
    return str(archivo_json), datos_iniciales


# --- Pruebas de Lógica ---


def test_encontrar_libro(biblioteca_prueba):
    """Prueba que encontramos un libro que existe."""
    _, biblioteca = biblioteca_prueba
    libro = encontrar_libro(biblioteca, "001")
    assert libro is not None
    assert libro["titulo"] == "Cien Años de Soledad"


def test_encontrar_libro_no_existe(biblioteca_prueba):
    """Prueba que devuelve None si el libro no existe."""
    _, biblioteca = biblioteca_prueba
    libro = encontrar_libro(biblioteca, "999")
    assert libro is None


def test_prestar_libro_exito(biblioteca_prueba):
    """Prueba un préstamo exitoso."""
    ruta_json, biblioteca = biblioteca_prueba

    # Acción
    biblioteca_act = prestar_libro(biblioteca, "001", "Luis")

    # Verificación
    libro_prestado = encontrar_libro(biblioteca_act, "001")
    assert libro_prestado["prestado_a"] == "Luis"

    # Verificamos persistencia
    guardar_datos(biblioteca_act, ruta_json)
    biblioteca_cargada = cargar_datos(ruta_json)
    assert encontrar_libro(biblioteca_cargada, "001")["prestado_a"] == "Luis"


def test_prestar_libro_ya_prestado(biblioteca_prueba):
    """Prueba que falla si el libro ya está prestado."""
    _, biblioteca = biblioteca_prueba

    # "002" ya está prestado a "Ana"
    with pytest.raises(ValueError, match="ya está prestado a Ana"):
        prestar_libro(biblioteca, "002", "Pedro")


def test_prestar_libro_no_encontrado(biblioteca_prueba):
    """Prueba que falla si el libro ID no existe."""
    _, biblioteca = biblioteca_prueba
    with pytest.raises(ValueError, match="no encontrado"):
        prestar_libro(biblioteca, "999", "Pedro")


def test_devolver_libro_exito(biblioteca_prueba):
    """Prueba una devolución exitosa."""
    ruta_json, biblioteca = biblioteca_prueba

    # "002" está prestado a "Ana"
    biblioteca_act = devolver_libro(biblioteca, "002")

    libro_devuelto = encontrar_libro(biblioteca_act, "002")
    assert libro_devuelto["prestado_a"] is None

    # Verificamos persistencia
    guardar_datos(biblioteca_act, ruta_json)
    biblioteca_cargada = cargar_datos(ruta_json)
    assert encontrar_libro(biblioteca_cargada, "002")["prestado_a"] is None


def test_devolver_libro_ya_disponible(biblioteca_prueba):
    """Prueba que falla si el libro ya estaba disponible."""
    _, biblioteca = biblioteca_prueba

    # "001" ya está disponible (prestado_a: None)
    with pytest.raises(ValueError, match="ya estaba disponible"):
        devolver_libro(biblioteca, "001")


def test_buscar_libro_encontrado(biblioteca_prueba):
    """Prueba la búsqueda (case-insensitive)."""
    _, biblioteca = biblioteca_prueba

    # Busca "python" (minúscula)
    resultados = buscar_libro(biblioteca, "python")
    assert len(resultados) == 2
    assert resultados[0]["libro_id"] == "002"
    assert resultados[1]["libro_id"] == "003"


def test_buscar_libro_no_encontrado(biblioteca_prueba):
    """Prueba una búsqueda sin resultados."""
    _, biblioteca = biblioteca_prueba
    resultados = buscar_libro(biblioteca, "Java")
    assert len(resultados) == 0
    assert resultados == []


def test_ver_libros_prestados(biblioteca_prueba):
    """Prueba que el filtro de libros prestados funciona."""
    _, biblioteca = biblioteca_prueba
    prestados = ver_libros_prestados(biblioteca)

    assert len(prestados) == 1
    assert prestados[0]["libro_id"] == "002"
