"""
Pruebas unitarias para el generador de reportes (CSV + JSON).
"""


import pytest

from ejercicio_14 import (
    generar_reporte,
    guardar_reporte,
    leer_csv_estudiantes,
    leer_json_cursos,
)

# --- Helpers para crear archivos de prueba ---


def crear_csv_prueba(tmp_path, lineas):
    archivo_path = tmp_path / "test_estudiantes.csv"
    try:
        with open(archivo_path, "w", newline="", encoding="utf-8") as f:
            f.writelines([linea + "\n" for linea in lineas])
    except Exception as e:
        print(f"Error creando archivo de prueba: {e}")
    return str(archivo_path)


def crear_json_prueba(tmp_path, contenido_json):
    archivo_path = tmp_path / "test_cursos.json"
    try:
        with open(archivo_path, "w", encoding="utf-8") as f:
            f.write(contenido_json)
    except Exception as e:
        print(f"Error creando archivo de prueba: {e}")
    return str(archivo_path)


# --- Pruebas ---


@pytest.fixture
def datos_prueba(tmp_path):
    """Fixture que crea los archivos CSV y JSON de prueba."""
    csv_lineas = [
        "id,nombre,cursos",
        "E01,Ana,\"101,102\"",
        "E02,Luis,101",
        "E03,Maria,",  # Sin cursos
        "E04,Juan,999",  # Curso desconocido
    ]
    json_contenido = """
    {
        "101": "Matemáticas",
        "102": "Python"
    }
    """
    ruta_csv = crear_csv_prueba(tmp_path, csv_lineas)
    ruta_json = crear_json_prueba(tmp_path, json_contenido)
    return ruta_csv, ruta_json


def test_leer_csv_estudiantes(datos_prueba):
    """Prueba la lectura y parseo del CSV."""
    ruta_csv, _ = datos_prueba
    estudiantes = leer_csv_estudiantes(ruta_csv)
    assert len(estudiantes) == 4
    assert estudiantes[0]["nombre"] == "Ana"
    assert estudiantes[0]["cursos"] == "101,102"
    assert estudiantes[2]["nombre"] == "Maria"
    assert estudiantes[2]["cursos"] == ""


def test_leer_json_cursos(datos_prueba):
    """Prueba la lectura y parseo del JSON."""
    _, ruta_json = datos_prueba
    cursos = leer_json_cursos(ruta_json)
    assert len(cursos) == 2
    assert cursos["101"] == "Matemáticas"
    assert cursos.get("999") is None


def test_generar_reporte_completo(datos_prueba):
    """Prueba la lógica de combinación del reporte."""
    ruta_csv, ruta_json = datos_prueba
    estudiantes = leer_csv_estudiantes(ruta_csv)
    cursos = leer_json_cursos(ruta_json)

    reporte = generar_reporte(estudiantes, cursos)

    # Verificamos los casos clave
    assert "Estudiante: Ana (ID: E01)" in reporte
    assert "  - [101] Matemáticas" in reporte
    assert "  - [102] Python" in reporte

    assert "Estudiante: Maria (ID: E03)" in reporte
    assert "  - No ha tomado cursos." in reporte

    assert "Estudiante: Juan (ID: E04)" in reporte
    assert "  - [999] Curso Desconocido" in reporte


def test_generar_reporte_datos_vacios():
    """Prueba que el reporte maneja datos vacíos."""
    reporte_vacio = generar_reporte([], {"101": "Curso"})
    assert "No hay datos suficientes" in reporte_vacio

    reporte_vacio_2 = generar_reporte([{"nombre": "Ana"}], {})
    assert "No hay datos suficientes" in reporte_vacio_2


def test_guardar_y_leer_reporte(tmp_path, datos_prueba):
    """Prueba que el archivo de reporte se guarda correctamente."""
    ruta_csv, ruta_json = datos_prueba
    ruta_reporte = tmp_path / "reporte_final.txt"

    estudiantes = leer_csv_estudiantes(ruta_csv)
    cursos = leer_json_cursos(ruta_json)

    reporte_str = generar_reporte(estudiantes, cursos)

    # Acción de guardar
    assert guardar_reporte(reporte_str, ruta_reporte)

    # Verificación leyendo el archivo
    with open(ruta_reporte, "r", encoding="utf-8") as f:
        contenido_guardado = f.read()

    assert contenido_guardado == reporte_str
    assert "Estudiante: Luis (ID: E02)" in contenido_guardado
