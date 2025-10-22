"""
Pruebas unitarias para el gestor de tareas (ejercicio 11).

Usamos el fixture 'tmp_path' de pytest para crear archivos
de prueba temporales y aislados.
"""

import pytest
from rich.console import Console

from ejercicio_11 import agregar_tarea, leer_tareas, mostrar_tareas_rich


def test_agregar_y_leer_tareas(tmp_path):
    """
    Prueba que se pueden agregar múltiples tareas y
    luego leerlas correctamente.

    Args:
        tmp_path (pathlib.Path): Fixture de pytest que provee
                                 un directorio temporal.
    """
    # 1. Definimos un archivo de prueba en el directorio temporal
    # (El operador '/' es la forma moderna de unir rutas)
    archivo_prueba = tmp_path / "test_tareas.txt"

    # 2. Acción: Agregamos tareas
    agregar_tarea("Comprar leche", archivo_prueba)
    agregar_tarea("Estudiar pytest", archivo_prueba)

    # 3. Verificación: Leemos las tareas
    tareas_leidas = leer_tareas(archivo_prueba)

    assert len(tareas_leidas) == 2
    assert tareas_leidas[0] == "Comprar leche"
    assert tareas_leidas[1] == "Estudiar pytest"


def test_leer_tareas_archivo_inexistente(tmp_path):
    """
    Prueba que leer_tareas devuelve una lista vacía si el
    archivo no existe (en lugar de fallar).
    """
    archivo_prueba = tmp_path / "archivo_que_no_existe.txt"

    tareas_leidas = leer_tareas(archivo_prueba)

    assert tareas_leidas == []


def test_agregar_tarea_append(tmp_path):
    """
    Prueba que agregar_tarea hace 'append' (añade al final)
    y no sobrescribe el archivo.
    """
    archivo_prueba = tmp_path / "test_append.txt"

    # 1. Primera tanda
    agregar_tarea("Tarea A", archivo_prueba)
    assert leer_tareas(archivo_prueba) == ["Tarea A"]

    # 2. Segunda tanda
    agregar_tarea("Tarea B", archivo_prueba)
    assert leer_tareas(archivo_prueba) == ["Tarea A", "Tarea B"]


def test_mostrar_tareas_rich_vacia(capsys):
    """
    Prueba que 'rich' muestra el mensaje correcto si no hay tareas.
    """
    # Creamos una consola simple para la prueba
    console = Console()

    # Llamamos a la función
    mostrar_tareas_rich(console, [])

    # Capturamos la salida
    captured = capsys.readouterr()

    # Verificamos
    assert "No hay tareas pendientes" in captured.out


def test_mostrar_tareas_rich_con_datos(capsys):
    """
    Prueba que 'rich' muestra las tareas en la tabla.
    """
    console = Console()
    tareas = ["Tarea 1", "Tarea 2"]
    mostrar_tareas_rich(console, tareas)

    captured = capsys.readouterr()

    assert "Lista de Tareas Pendientes" in captured.out
    assert "Tarea 1" in captured.out
    assert "Tarea 2" in captured.out
    assert "Nro." in captured.out
