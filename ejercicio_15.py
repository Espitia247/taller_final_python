"""
Módulo principal del Mini Sistema de Biblioteca.

Gestiona el préstamo y devolución de libros, almacenando
el estado en un archivo 'biblioteca.json'.
Utiliza 'rich' para una presentación de datos profesional.
"""

import json
import os
from typing import Any, Dict, List, Optional

from rich.console import Console
from rich.table import Table

# --- Constantes y Tipos ---
Libro = Dict[str, Any]
Biblioteca = List[Libro]
RUTA_BASE = os.path.dirname(__file__)
ARCHIVO_JSON = os.path.join(RUTA_BASE, "biblioteca.json")


# --- Funciones de Datos (Persistencia) ---


def cargar_datos(archivo: str = ARCHIVO_JSON) -> Biblioteca:
    """
    Carga la lista de libros desde el archivo JSON.

    Args:
        archivo (str, optional): Ruta al archivo de datos.

    Returns:
        Biblioteca: Lista de diccionarios de libros.
                    Devuelve una lista vacía si no existe.
    """
    try:
        with open(archivo, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        # Si no existe o está corrupto, empezamos de cero
        return []


def guardar_datos(biblioteca: Biblioteca, archivo: str = ARCHIVO_JSON) -> bool:
    """
    Guarda el estado actual de la biblioteca en el archivo JSON.

    Args:
        biblioteca (Biblioteca): La lista de libros a guardar.
        archivo (str, optional): Ruta al archivo de datos.

    Returns:
        bool: True si se guardó con éxito, False si no.
    """
    try:
        with open(archivo, "w", encoding="utf-8") as f:
            json.dump(biblioteca, f, indent=4, ensure_ascii=False)
            return True
    except IOError as e:
        print(f"Error al guardar datos: {e}")
        return False


# --- Funciones de Lógica de Negocio ---


def encontrar_libro(biblioteca: Biblioteca, libro_id: str) -> Optional[Libro]:
    """
    Busca un libro por su ID en la biblioteca.

    Args:
        biblioteca (Biblioteca): La lista de libros.
        libro_id (str): El ID del libro a buscar (ej: "001").

    Returns:
        Optional[Libro]: El diccionario del libro si se encuentra,
                         o None si no.
    """
    for libro in biblioteca:
        if libro["libro_id"] == libro_id:
            return libro
    return None


def prestar_libro(
    biblioteca: Biblioteca, libro_id: str, nombre_aprendiz: str
) -> Biblioteca:
    """
    Marca un libro como prestado a un aprendiz.

    Args:
        biblioteca (Biblioteca): La biblioteca actual.
        libro_id (str): El ID del libro a prestar.
        nombre_aprendiz (str): Nombre del aprendiz.

    Returns:
        Biblioteca: La biblioteca actualizada.

    Raises:
        ValueError: Si el libro no se encuentra o ya está prestado.
    """
    libro = encontrar_libro(biblioteca, libro_id)

    if libro is None:
        raise ValueError(f"Error: Libro con ID '{libro_id}' no encontrado.")

    if libro["prestado_a"] is not None:
        raise ValueError(
            f"Error: El libro '{libro['titulo']}' "
            f"ya está prestado a {libro['prestado_a']}."
        )

    # Actualizamos el estado
    libro["prestado_a"] = nombre_aprendiz
    return biblioteca


def devolver_libro(biblioteca: Biblioteca, libro_id: str) -> Biblioteca:
    """
    Marca un libro como devuelto (disponible).

    Args:
        biblioteca (Biblioteca): La biblioteca actual.
        libro_id (str): El ID del libro a devolver.

    Returns:
        Biblioteca: La biblioteca actualizada.

    Raises:
        ValueError: Si el libro no se encuentra o ya estaba disponible.
    """
    libro = encontrar_libro(biblioteca, libro_id)

    if libro is None:
        raise ValueError(f"Error: Libro con ID '{libro_id}' no encontrado.")

    if libro["prestado_a"] is None:
        raise ValueError(f"Error: El libro '{libro['titulo']}' ya estaba disponible.")

    # Actualizamos el estado
    libro["prestado_a"] = None
    return biblioteca


def buscar_libro(biblioteca: Biblioteca, query: str) -> Biblioteca:
    """
    Busca libros por título que contengan el 'query'. No distingue mayúsculas.

    Args:
        biblioteca (Biblioteca): La lista de libros.
        query (str): El texto a buscar en el título.

    Returns:
        Biblioteca: Una lista de libros que coinciden.
    """
    query = query.lower()
    return [libro for libro in biblioteca if query in libro["titulo"].lower()]


def ver_libros_prestados(biblioteca: Biblioteca) -> Biblioteca:
    """
    Devuelve una lista de todos los libros que están prestados.

    Args:
        biblioteca (Biblioteca): La lista de libros.

    Returns:
        Biblioteca: Una lista solo con los libros prestados.
    """
    return [libro for libro in biblioteca if libro["prestado_a"] is not None]


# --- Funciones de Presentación (rich) ---


def mostrar_libros_rich(console: Console, libros: Biblioteca, titulo: str) -> None:
    """
    Muestra una lista de libros en una tabla de 'rich'.

    Args:
        console (Console): La instancia de la consola.
        libros (Biblioteca): La lista de libros a mostrar.
        titulo (str): El título para la tabla.
    """
    if not libros:
        console.print(f"[yellow]No se encontraron libros para: {titulo}[/yellow]")
        return

    table = Table(title=titulo, title_style="bold blue")
    table.add_column("ID", style="cyan")
    table.add_column("Título", style="magenta")
    table.add_column("Estado", style="yellow")
    table.add_column("Prestado a", style="green")

    for libro in libros:
        prestado_a = libro["prestado_a"]
        if prestado_a is None:
            estado = "[green]Disponible[/green]"
            prestado_a_str = "---"
        else:
            estado = "[red]Prestado[/red]"
            prestado_a_str = prestado_a

        table.add_row(libro["libro_id"], libro["titulo"], estado, prestado_a_str)

    console.print(table)


def crear_datos_demo_si_no_existen() -> None:
    """
    Crea un 'biblioteca.json' de ejemplo si no existe.
    """
    if not os.path.exists(ARCHIVO_JSON):
        print("Creando 'biblioteca.json' de demostración...")
        demo_data: Biblioteca = [
            {"libro_id": "001", "titulo": "Cien Años de Soledad", "prestado_a": None},
            {
                "libro_id": "002",
                "titulo": "El Señor de los Anillos",
                "prestado_a": None,
            },
            {
                "libro_id": "003",
                "titulo": "Python para Dummies",
                "prestado_a": "Ana Garcia",
            },
            {"libro_id": "004", "titulo": "Clean Code", "prestado_a": None},
        ]
        guardar_datos(demo_data)


# --- Aplicación Principal ---


def main():
    """
    Función principal que ejecuta el menú del sistema de biblioteca.
    """
    console = Console()
    console.print("[bold green]--- Mini Sistema de Biblioteca SENA ---[/bold green]")

    # Asegura que el archivo exista para la demo
    crear_datos_demo_si_no_existen()

    # Carga inicial
    biblioteca = cargar_datos()

    while True:
        console.print("\n[cyan]Menú Principal:[/cyan]")
        console.print("1. Prestar libro")
        console.print("2. Devolver libro")
        console.print("3. Buscar libro (por título)")
        console.print("4. Ver libros prestados")
        console.print("5. Ver todos los libros")
        console.print("6. Salir")

        opcion = console.input("[bold]Elige una opción: [/bold]")

        try:
            if opcion == "1":
                libro_id = console.input("ID del libro a prestar (ej: 001): ")
                aprendiz = console.input("Nombre del aprendiz: ")
                biblioteca = prestar_libro(biblioteca, libro_id, aprendiz)
                guardar_datos(biblioteca)  # Persistencia
                console.print(
                    f"[green]¡Libro {libro_id} prestado a {aprendiz}![/green]"
                )

            elif opcion == "2":
                libro_id = console.input("ID del libro a devolver: ")
                biblioteca = devolver_libro(biblioteca, libro_id)
                guardar_datos(biblioteca)  # Persistencia
                console.print(f"[green]¡Libro {libro_id} devuelto![/green]")

            elif opcion == "3":
                query = console.input("Texto a buscar en el título: ")
                resultados = buscar_libro(biblioteca, query)
                mostrar_libros_rich(console, resultados, f"Resultados para: '{query}'")

            elif opcion == "4":
                prestados = ver_libros_prestados(biblioteca)
                mostrar_libros_rich(console, prestados, "Libros Actualmente Prestados")

            elif opcion == "5":
                mostrar_libros_rich(console, biblioteca, "Inventario Completo")

            elif opcion == "6":
                console.print("[bold blue]¡Gracias por usar el sistema![/bold blue]")
                break

            else:
                console.print(f"[red]Opción '{opcion}' no válida.[/red]")

        except ValueError as e:
            # Captura errores de lógica (no encontrado, ya prestado)
            console.print(f"[red]{e}[/red]")
        except Exception as e:
            console.print(f"[bold red]Error inesperado: {e}[/bold red]")


if __name__ == "__main__":
    main()
