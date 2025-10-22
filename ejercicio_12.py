"""
Módulo para analizar archivos CSV de estudiantes.

Lee un archivo .csv, calcula estadísticas (promedio, max, min)
de una columna numérica específica y muestra los resultados en
una tabla de 'rich'.
"""

import csv
from typing import Dict, List, Optional

from rich.console import Console
from rich.table import Table


def analizar_csv(nombre_archivo: str, columna: str) -> Dict[str, Optional[float]]:
    """
    Lee un archivo CSV y calcula el promedio, máximo y mínimo
    de una columna numérica específica.

    Args:
        nombre_archivo (str): La ruta al archivo .csv.
        columna (str): El nombre de la columna numérica a analizar
                       (ej: "calificación").

    Returns:
        Dict[str, Optional[float]]: Un diccionario con "promedio", "maximo",
                                     y "minimo". Devuelve None para
                                     los valores si no hay datos numéricos.

    Raises:
        FileNotFoundError: Si el archivo CSV no se encuentra.
        KeyError: Si la columna especificada no existe en el CSV.
        ValueError: Si la columna existe pero no se puede convertir a número.
    """
    valores: List[float] = []

    try:
        with open(nombre_archivo, mode="r", encoding="utf-8") as f:
            # DictReader convierte cada fila en un diccionario
            lector = csv.DictReader(f)

            for fila in lector:
                try:
                    # Usamos .get() para verificar si la columna existe
                    valor_str = fila[columna]
                    valores.append(float(valor_str))
                except KeyError:
                    # Lanzamos un error claro si la columna no está
                    raise KeyError(f"La columna '{columna}' no existe en el CSV.")
                except (ValueError, TypeError):
                    # Omitimos filas donde el valor no es un número
                    print(
                        f"Advertencia: Valor no numérico '{fila[columna]}' "
                        f"encontrado en la fila {lector.line_num}, se omitirá."
                    )

    except FileNotFoundError:
        print(f"Error: El archivo '{nombre_archivo}' no fue encontrado.")
        raise

    # --- Cálculo de Estadísticas ---
    if not valores:
        return {"promedio": None, "maximo": None, "minimo": None}

    promedio = sum(valores) / len(valores)
    maximo = max(valores)
    minimo = min(valores)

    return {"promedio": promedio, "maximo": maximo, "minimo": minimo}


def mostrar_analisis_rich(
    console: Console, resultados: Dict[str, Optional[float]], columna_analizada: str
) -> None:
    """
    Muestra el diccionario de resultados del análisis en una tabla de 'rich'.

    Args:
        console (Console): La instancia de la consola de rich.
        resultados (Dict[str, Optional[float]]): El diccionario de resultados.
        columna_analizada (str): El nombre de la columna que se analizó.
    """
    table = Table(
        title=f"Análisis de la Columna: '{columna_analizada}'",
        title_style="bold magenta",
    )
    table.add_column("Estadística", style="cyan")
    table.add_column("Valor", style="green", justify="right")

    if resultados["promedio"] is None:
        table.add_row("Datos", "No se encontraron datos numéricos.")
    else:
        table.add_row("Promedio", f"{resultados['promedio']:.2f}")
        table.add_row("Máximo", f"{resultados['maximo']:.2f}")
        table.add_row("Mínimo", f"{resultados['minimo']:.2f}")

    console.print(table)


def main():
    """
    Función principal para demostrar el análisis de CSV.
    """
    console = Console()
    console.print("[bold blue]--- Analizador de Datos CSV ---[/bold blue]")

    # --- Creación de un CSV de ejemplo ---
    archivo_demo = "estudiantes.csv"
    try:
        with open(archivo_demo, mode="w", newline="", encoding="utf-8") as f:
            escritor = csv.writer(f)
            escritor.writerow(["nombre", "edad", "calificacion"])
            escritor.writerow(["Ana", "20", "4.5"])
            escritor.writerow(["Luis", "22", "3.2"])
            escritor.writerow(["Marta", "19", "2.8"])
            escritor.writerow(["Juan", "21", "5.0"])
            escritor.writerow(["Sofia", "23", "N/A"])  # Dato no numérico
    except IOError as e:
        console.print(f"[red]Error creando CSV de demo: {e}[/red]")
        return

    console.print(f"[green]Archivo '{archivo_demo}' creado para la demo.[/green]")

    # --- Análisis de Calificaciones ---
    columna_a_analizar = "calificacion"
    try:
        stats_calificacion = analizar_csv(archivo_demo, columna_a_analizar)
        mostrar_analisis_rich(console, stats_calificacion, columna_a_analizar)
    except (FileNotFoundError, KeyError, ValueError) as e:
        console.print(f"[red]Error en el análisis: {e}[/red]")

    # --- Análisis de Edad ---
    columna_a_analizar = "edad"
    try:
        stats_edad = analizar_csv(archivo_demo, columna_a_analizar)
        mostrar_analisis_rich(console, stats_edad, columna_a_analizar)
    except (FileNotFoundError, KeyError, ValueError) as e:
        console.print(f"[red]Error en el análisis: {e}[/red]")


if __name__ == "__main__":
    main()
