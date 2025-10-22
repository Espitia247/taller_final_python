"""
Módulo para generar un reporte de estudiantes y sus cursos.

Combina datos de un archivo 'estudiantes.csv' y 'cursos.json'
para generar un 'reporte.txt'.
"""

import csv
import json
import os
from typing import Any, Dict, List

from rich.console import Console
from rich.panel import Panel

# --- Rutas de Archivos (Constantes) ---
RUTA_BASE = os.path.dirname(__file__)
ARCHIVO_CSV = os.path.join(RUTA_BASE, "estudiantes.csv")
ARCHIVO_JSON = os.path.join(RUTA_BASE, "cursos.json")
ARCHIVO_REPORTE = os.path.join(RUTA_BASE, "reporte.txt")


# --- Funciones de Lectura de Datos ---


def leer_csv_estudiantes(archivo: str = ARCHIVO_CSV) -> List[Dict[str, Any]]:
    """
    Lee el archivo CSV de estudiantes y lo convierte en una lista de dicts.

    Args:
        archivo (str, optional): Ruta al archivo CSV.

    Returns:
        List[Dict[str, Any]]: Lista de estudiantes.
                              Ej: [{"id": "E001", "nombre": "Ana", "cursos": "101,102"}]
    """
    try:
        with open(archivo, mode="r", encoding="utf-8") as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo {archivo}")
        return []
    except Exception as e:
        print(f"Error al leer el CSV: {e}")
        return []


def leer_json_cursos(archivo: str = ARCHIVO_JSON) -> Dict[str, str]:
    """
    Lee el archivo JSON de cursos y lo convierte en un diccionario.

    Args:
        archivo (str, optional): Ruta al archivo JSON.

    Returns:
        Dict[str, str]: Diccionario de cursos.
                        Ej: {"101": "Matemáticas", "102": "Programación"}
    """
    try:
        with open(archivo, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo {archivo}")
        return {}
    except json.JSONDecodeError:
        print(f"Error: El archivo JSON {archivo} está corrupto.")
        return {}


# --- Funciones de Lógica y Escritura ---


def generar_reporte(estudiantes: List[Dict[str, Any]], cursos: Dict[str, str]) -> str:
    """
    Combina la información de estudiantes y cursos para generar un
    reporte textual.

    Args:
        estudiantes: La lista de datos de estudiantes.
        cursos: El diccionario de cursos.

    Returns:
        str: Un string formateado con el reporte completo.
    """
    reporte = "--- Reporte de Cursos por Estudiante ---\n\n"

    if not estudiantes or not cursos:
        return reporte + "No hay datos suficientes para generar el reporte.\n"

    for est in estudiantes:
        nombre = est.get("nombre", "N/A")
        id_est = est.get("id", "N/A")
        reporte += f"Estudiante: {nombre} (ID: {id_est})\n"

        # Obtenemos los IDs de los cursos (ej: "101,102")
        ids_cursos_str = est.get("cursos", "")

        if not ids_cursos_str:
            reporte += "  - No ha tomado cursos.\n\n"
            continue

        # Convertimos "101,102" en ["101", "102"]
        ids_cursos_lista = ids_cursos_str.split(",")

        for id_curso in ids_cursos_lista:
            # Buscamos el nombre del curso en el dict,
            # si no existe, ponemos "Curso Desconocido"
            nombre_curso = cursos.get(id_curso.strip(), "Curso Desconocido")
            reporte += f"  - [{id_curso.strip()}] {nombre_curso}\n"

        reporte += "\n"  # Espacio entre estudiantes

    return reporte


def guardar_reporte(contenido: str, archivo: str = ARCHIVO_REPORTE) -> bool:
    """
    Guarda el string del reporte en un archivo de texto.

    Args:
        contenido (str): El texto a guardar.
        archivo (str, optional): Ruta al archivo de reporte.

    Returns:
        bool: True si se guardó, False si hubo error.
    """
    try:
        with open(archivo, "w", encoding="utf-8") as f:
            f.write(contenido)
        return True
    except IOError as e:
        print(f"Error al guardar el reporte en {archivo}: {e}")
        return False


# --- Aplicación Principal ---


def crear_archivos_demo():
    """Crea un CSV y un JSON de demostración."""
    console = Console()
    try:
        # Crear estudiantes.csv
        with open(ARCHIVO_CSV, "w", newline="", encoding="utf-8") as f:
            escritor = csv.writer(f)
            escritor.writerow(["id", "nombre", "cursos"])
            escritor.writerow(["E001", "Ana Garcia", "101,102"])
            escritor.writerow(["E002", "Luis Martinez", "101,103"])
            escritor.writerow(["E003", "Maria Perez", ""])  # Sin cursos
            escritor.writerow(["E004", "Juan Diaz", "102,999"])  # 999 no existe

        # Crear cursos.json
        cursos_demo = {
            "101": "Matemáticas Avanzadas",
            "102": "Programación Python",
            "103": "Bases de Datos SQL",
        }
        with open(ARCHIVO_JSON, "w", encoding="utf-8") as f:
            json.dump(cursos_demo, f, indent=2)

        console.print(
            f"[green]Archivos '{ARCHIVO_CSV}' y '{ARCHIVO_JSON}' creados.[/green]"
        )

    except IOError as e:
        console.print(f"[red]Error creando archivos demo: {e}[/red]")


def main():
    """
    Función principal que orquesta la generación del reporte.
    """
    console = Console()
    console.print("[bold blue]--- Generador de Reportes (CSV + JSON) ---[/bold blue]")

    # 1. Crear archivos de ejemplo
    crear_archivos_demo()

    # 2. Leer los datos
    lista_estudiantes = leer_csv_estudiantes()
    dict_cursos = leer_json_cursos()

    if not lista_estudiantes or not dict_cursos:
        console.print("[red]No se pudieron leer los archivos de datos. Saliendo.[/red]")
        return

    # 3. Generar el reporte (string)
    reporte_generado = generar_reporte(lista_estudiantes, dict_cursos)

    # 4. Mostrar el reporte en consola con 'rich'
    console.print(
        Panel(reporte_generado, title="Reporte a Guardar", border_style="yellow")
    )

    # 5. Guardar el reporte en 'reporte.txt'
    if guardar_reporte(reporte_generado):
        console.print(
            f"[green]¡Reporte guardado exitosamente en '{ARCHIVO_REPORTE}'![/green]"
        )
    else:
        console.print("[red]No se pudo guardar el reporte.[/red]")


if __name__ == "__main__":
    main()
