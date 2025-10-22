"""
Pruebas unitarias para el analizador de CSV.
"""


import pytest

from ejercicio_12 import analizar_csv


# Helper para crear un CSV de prueba
def crear_csv_prueba(tmp_path, nombre, lineas):
    archivo_path = tmp_path / nombre
    try:
        with open(archivo_path, "w", newline="", encoding="utf-8") as f:
            f.writelines([linea + "\n" for linea in lineas])
    except Exception as e:
        print(f"Error creando archivo de prueba: {e}")
    return str(archivo_path)


def test_analizar_csv_calificaciones(tmp_path):
    """
    Prueba el cálculo de estadísticas en una columna válida.
    """
    lineas = ["nombre,edad,calificacion", "Ana,20,4.5", "Luis,22,3.5", "Marta,19,2.5"]
    archivo = crear_csv_prueba(tmp_path, "test1.csv", lineas)

    # (4.5 + 3.5 + 2.5) / 3 = 10.5 / 3 = 3.5
    resultado = analizar_csv(archivo, "calificacion")

    assert resultado["promedio"] == pytest.approx(3.5)
    assert resultado["maximo"] == 4.5
    assert resultado["minimo"] == 2.5


def test_analizar_csv_datos_no_numericos(tmp_path):
    """
    Prueba que la función omite valores no numéricos
    y calcula con el resto.
    """
    lineas = [
        "nombre,edad,calificacion",
        "Ana,20,5.0",
        "Luis,22,N/A",  # Omitir
        "Marta,19,4.0",
        "Juan,21,texto",  # Omitir
    ]
    archivo = crear_csv_prueba(tmp_path, "test2.csv", lineas)

    # (5.0 + 4.0) / 2 = 4.5
    resultado = analizar_csv(archivo, "calificacion")

    assert resultado["promedio"] == pytest.approx(4.5)
    assert resultado["maximo"] == 5.0
    assert resultado["minimo"] == 4.0


def test_analizar_csv_sin_datos_validos(tmp_path):
    """
    Prueba el caso donde la columna existe pero no hay
    datos numéricos válidos.
    """
    lineas = [
        "nombre,calificacion",
        "Ana,N/A",
        "Luis,---",
    ]
    archivo = crear_csv_prueba(tmp_path, "test3.csv", lineas)
    esperado = {"promedio": None, "maximo": None, "minimo": None}
    assert analizar_csv(archivo, "calificacion") == esperado


def test_analizar_csv_columna_inexistente(tmp_path):
    """
    Prueba que se lanza un KeyError si la columna no existe.
    """
    lineas = ["nombre,edad", "Ana,20"]
    archivo = crear_csv_prueba(tmp_path, "test4.csv", lineas)

    with pytest.raises(KeyError, match="La columna 'calificacion' no existe"):
        analizar_csv(archivo, "calificacion")


def test_analizar_csv_archivo_no_encontrado():
    """
    Prueba que se lanza FileNotFoundError si el archivo no existe.
    """
    with pytest.raises(FileNotFoundError):
        analizar_csv("archivo_falso_que_no_existe.csv", "columna")


def test_analizar_csv_archivo_vacio(tmp_path):
    """
    Prueba el caso de un archivo CSV completamente vacío.
    (DictReader no lanzará KeyError, solo devolverá 0 filas).
    """
    archivo = crear_csv_prueba(tmp_path, "vacio.csv", [])
    esperado = {"promedio": None, "maximo": None, "minimo": None}
    assert analizar_csv(archivo, "calificacion") == esperado
