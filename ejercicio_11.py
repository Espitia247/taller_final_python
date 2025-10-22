"""
Módulo para gestionar una lista de tareas (To-Do list).

Permite agregar tareas y verlas en una tabla formateada
usando 'rich'. Las tareas se guardan en un archivo .txt.
"""

import os  # Lo usaremos solo para la ruta del archivo
from typing import List

from rich.console import Console
from rich.table import Table

# --- Constantes ---
# Definimos el nombre del archivo como una constante global
# Usamos os.path.join para que funcione en cualquier S.O.
NOMBRE_ARCHIVO = os.path.join(os.path.dirname(__file__), "tareas.txt")


# --- Funciones de Lógica ---


def agregar_tarea(tarea: str, archivo: str = NOMBRE_ARCHIVO) -> None:
    """
    Añade una nueva tarea al final del archivo de tareas.

    Args:
        tarea (str): La descripción de la tarea a añadir.
        archivo (str, optional): La ruta al archivo.
                                 Default a la constante NOMBRE_ARCHIVO.
    """
    # Usamos 'a' (append) para añadir al final sin borrar lo anterior
    # Usamos encoding='utf-8' para soportar tildes y caracteres especiales
    try:
        with open(archivo, "a", encoding="utf-8") as f:
            f.write(f"{tarea}\n")
    except IOError as e:
        print(f"Error al escribir en el archivo: {e}")


def leer_tareas(archivo: str = NOMBRE_ARCHIVO) -> List[str]:
    """
    Lee todas las tareas del archivo y las devuelve como una lista.

    Args:
        archivo (str, optional): La ruta al archivo.
                                 Default a la constante NOMBRE_ARCHIVO.

    Returns:
        List[str]: Una lista de strings, donde cada string es una tarea.
                   Devuelve una lista vacía si el archivo no existe.
    """
    tareas: List[str] = []
    try:
        with open(archivo, "r", encoding="utf-8") as f:
            # .readlines() devuelve una lista, .strip() quita el '\n'
            tareas = [linea.strip() for linea in f.readlines()]
    except FileNotFoundError:
        # Es normal que el archivo no exista la primera vez
        pass
    except IOError as e:
        print(f"Error al leer el archivo: {e}")

    return tareas


# --- Funciones de Presentación ---


def mostrar_tareas_rich(console: Console, tareas: List[str]) -> None:
    """
    Muestra la lista de tareas en una tabla de 'rich'.

    Args:
        console (Console): La instancia de la consola de rich.
        tareas (List[str]): La lista de tareas a mostrar.
    """
    if not tareas:
        console.print("[yellow]No hay tareas pendientes. ¡Añade una![/yellow]")
        return

    # Crear la tabla
    table = Table(title="Lista de Tareas Pendientes", title_style="bold green")
    table.add_column("Nro.", style="cyan", justify="right")
    table.add_column("Descripción de la Tarea", style="magenta")

    # Añadir filas
    for i, tarea in enumerate(tareas, 1):
        table.add_row(str(i), tarea)

    # Imprimir la tabla
    console.print(table)


# --- Función Principal (Aplicación) ---


def main():
    """
    Función principal que ejecuta el menú de la aplicación de tareas.
    """
    console = Console()
    console.print("[bold blue]¡Bienvenido a tu Gestor de Tareas![/bold blue]")

    while True:
        console.print("\n[cyan]¿Qué deseas hacer?[/cyan]")
        console.print("1. [green]Agregar[/green] una nueva tarea")
        console.print("2. [yellow]Ver[/yellow] todas las tareas")
        console.print("3. [red]Salir[/red]")

        opcion = console.input("[bold]Elige una opción (1, 2, 3): [/bold]")

        if opcion == "1":
            tarea_nueva = console.input("Escribe la nueva tarea: ")
            if tarea_nueva:
                agregar_tarea(tarea_nueva)
                console.print(
                    f"[green]¡Tarea '[italic]{tarea_nueva}[/italic]' agregada![/green]"
                )
            else:
                console.print("[red]La tarea no puede estar vacía.[/red]")

        elif opcion == "2":
            tareas_actuales = leer_tareas()
            mostrar_tareas_rich(console, tareas_actuales)

        elif opcion == "3":
            console.print("[bold blue]¡Hasta pronto![/bold blue]")
            break

        else:
            console.print(
                f"[red]Opción '{opcion}' no válida. Inténtalo de nuevo.[/red]"
            )


if __name__ == "__main__":
    main()
