"""
Pruebas unitarias para el gestor de inventario con JSON.
"""


import pytest

from ejercicio_13 import (
    agregar_producto,
    cargar_inventario,
    guardar_inventario,
    vender_producto,
)


@pytest.fixture
def archivo_json_prueba(tmp_path):
    """Fixture que crea una ruta a un archivo JSON temporal."""
    return tmp_path / "test_inventario.json"


def test_cargar_inventario_vacio_si_no_existe(archivo_json_prueba):
    """
    Prueba que cargar_inventario devuelve [] si el archivo no existe.
    """
    inventario = cargar_inventario(archivo_json_prueba)
    assert inventario == []


def test_guardar_y_cargar_inventario(archivo_json_prueba):
    """
    Prueba que los datos guardados son los mismos que se cargan.
    """
    inventario_original = [
        {"id": 1, "nombre": "Manzanas", "cantidad": 50, "precio": 1.5}
    ]

    # Acción de Guardar
    assert guardar_inventario(inventario_original, archivo_json_prueba)

    # Acción de Cargar
    inventario_cargado = cargar_inventario(archivo_json_prueba)

    # Verificación
    assert inventario_cargado == inventario_original


def test_cargar_inventario_json_corrupto(archivo_json_prueba):
    """
    Prueba que devuelve [] si el JSON está mal formateado.
    """
    # Escribimos JSON inválido
    with open(archivo_json_prueba, "w") as f:
        f.write("{esto no es json,")

    inventario = cargar_inventario(archivo_json_prueba)
    assert inventario == []


def test_agregar_producto_nuevo(archivo_json_prueba):
    """
    Prueba que agregar_producto añade un ítem nuevo y guarda en JSON.
    """
    inventario = cargar_inventario(archivo_json_prueba)  # []
    inventario = agregar_producto(inventario, "Peras", 30, 2.0)

    # Guardamos el cambio
    guardar_inventario(inventario, archivo_json_prueba)

    # Verificamos cargando desde el archivo
    inventario_cargado = cargar_inventario(archivo_json_prueba)
    assert len(inventario_cargado) == 1
    assert inventario_cargado[0]["nombre"] == "Peras"
    assert inventario_cargado[0]["cantidad"] == 30


def test_agregar_producto_actualizar_stock(archivo_json_prueba):
    """
    Prueba que agregar_producto actualiza la cantidad si ya existe.
    """
    # Estado inicial
    inventario = [{"id": 1, "nombre": "Manzanas", "cantidad": 50, "precio": 1.5}]
    guardar_inventario(inventario, archivo_json_prueba)

    # Acción
    inventario_cargado = cargar_inventario(archivo_json_prueba)
    inventario_actualizado = agregar_producto(inventario_cargado, "Manzanas", 25, 1.5)
    guardar_inventario(inventario_actualizado, archivo_json_prueba)

    # Verificación
    inventario_final = cargar_inventario(archivo_json_prueba)
    assert len(inventario_final) == 1
    assert inventario_final[0]["cantidad"] == 75


def test_vender_producto_exitoso(archivo_json_prueba):
    """
    Prueba una venta exitosa y verifica la persistencia.
    """
    inventario = [{"id": 1, "nombre": "Uvas", "cantidad": 100, "precio": 3.0}]
    guardar_inventario(inventario, archivo_json_prueba)

    # Acción
    inventario_cargado = cargar_inventario(archivo_json_prueba)
    inventario_actualizado = vender_producto(inventario_cargado, "Uvas", 40)
    guardar_inventario(inventario_actualizado, archivo_json_prueba)

    # Verificación
    inventario_final = cargar_inventario(archivo_json_prueba)
    assert inventario_final[0]["cantidad"] == 60


def test_vender_producto_stock_insuficiente(archivo_json_prueba):
    """
    Prueba que vender lanza ValueError si no hay stock.
    """
    inventario = [{"id": 1, "nombre": "Uvas", "cantidad": 10, "precio": 3.0}]
    guardar_inventario(inventario, archivo_json_prueba)

    inventario_cargado = cargar_inventario(archivo_json_prueba)

    # Verificación de la excepción
    with pytest.raises(ValueError, match="Stock insuficiente"):
        vender_producto(inventario_cargado, "Uvas", 20)


def test_vender_producto_inexistente(archivo_json_prueba):
    """
    Prueba que vender lanza ValueError si el producto no existe.
    """
    inventario = []
    guardar_inventario(inventario, archivo_json_prueba)

    inventario_cargado = cargar_inventario(archivo_json_prueba)

    with pytest.raises(ValueError, match="no encontrado"):
        vender_producto(inventario_cargado, "Piñas", 5)
