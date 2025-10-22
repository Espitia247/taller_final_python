"""
Módulo para gestionar un inventario de productos con persistencia
en un archivo JSON (inventario.json).

Permite cargar, guardar, agregar, vender y mostrar el inventario.
"""

import json
import os
from typing import Any, Dict, List

from rich.console import Console
from rich.table import Table

# --- Constantes y Tipos ---
Inventario = List[Dict[str, Any]]
NOMBRE_ARCHIVO = os.path.join(os.path.dirname(__file__), "inventario.json")


# --- Funciones de Lógica de Datos (JSON) ---


def cargar_inventario(archivo: str = NOMBRE_ARCHIVO) -> Inventario:
    """
    Carga el inventario desde un archivo JSON.

    Args:
        archivo (str, optional): Ruta al archivo JSON.

    Returns:
        Inventario: La lista de diccionarios del inventario.
                    Devuelve una lista vacía si el archivo no existe
                    o contiene datos inválidos.
    """
    try:
        with open(archivo, "r", encoding="utf-8") as f:
            datos = json.load(f)
            # Verificamos que los datos sean una lista
            if isinstance(datos, list):
                return datos
            else:
                print(
                    f"Advertencia: {archivo} no contenía una lista. "
                    "Iniciando inventario vacío."
                )
                return []
    except FileNotFoundError:
        # Normal si es la primera ejecución
        return []
    except json.JSONDecodeError:
        print(
            f"Error: {archivo} está corrupto o mal formateado. "
            "Iniciando inventario vacío."
        )
        return []
    except IOError as e:
        print(f"Error al leer {archivo}: {e}")
        return []


def guardar_inventario(inventario: Inventario, archivo: str = NOMBRE_ARCHIVO) -> bool:
    """
    Guarda el estado actual del inventario en un archivo JSON.

    Args:
        inventario (Inventario): La lista de productos a guardar.
        archivo (str, optional): Ruta al archivo JSON.

    Returns:
        bool: True si se guardó con éxito, False en caso contrario.
    """
    try:
        with open(archivo, "w", encoding="utf-8") as f:
            # indent=4 hace que el JSON sea legible (pretty-print)
            json.dump(inventario, f, indent=4, ensure_ascii=False)
            return True
    except IOError as e:
        print(f"Error fatal al guardar en {archivo}: {e}")
        return False


# --- Funciones de Lógica de Negocio ---


def agregar_producto(
    inventario: Inventario, nombre: str, cantidad: int, precio: float
) -> Inventario:
    """
    Agrega un nuevo producto al inventario.
    Si el producto ya existe (por nombre), actualiza su cantidad.

    Args:
        inventario (Inventario): El inventario actual.
        nombre (str): Nombre del producto.
        cantidad (int): Cantidad a agregar.
        precio (float): Precio unitario.

    Returns:
        Inventario: El inventario actualizado.
    """
    # Buscamos si el producto ya existe
    for producto in inventario:
        if producto["nombre"].lower() == nombre.lower():
            producto["cantidad"] += cantidad
            # Opcional: actualizar precio si se desea
            # producto["precio"] = precio
            return inventario

    # Si no existe, lo creamos
    nuevo_producto = {
        "id": len(inventario) + 1,  # ID simple
        "nombre": nombre,
        "cantidad": cantidad,
        "precio": precio,
    }
    inventario.append(nuevo_producto)
    return inventario


def vender_producto(
    inventario: Inventario, nombre_producto: str, cantidad_a_vender: int
) -> Inventario:
    """
    Resta la cantidad de un producto vendido del inventario.

    Args:
        inventario (Inventario): El inventario actual.
        nombre_producto (str): Nombre del producto a vender.
        cantidad_a_vender (int): Cuántas unidades se venden.

    Returns:
        Inventario: El inventario actualizado.

    Raises:
        ValueError: Si el producto no existe o no hay stock suficiente.
    """
    for producto in inventario:
        if producto["nombre"].lower() == nombre_producto.lower():
            if producto["cantidad"] >= cantidad_a_vender:
                producto["cantidad"] -= cantidad_a_vender
                return inventario
            else:
                raise ValueError(
                    f"Stock insuficiente. "
                    f"Solo quedan {producto['cantidad']} de '{nombre_producto}'."
                )

    raise ValueError(f"Producto '{nombre_producto}' no encontrado en el inventario.")


# --- Presentación ---


def mostrar_inventario_rich(console: Console, inventario: Inventario) -> None:
    """
    Muestra el inventario actual en una tabla de 'rich'.

    Args:
        console (Console): La instancia de la consola de rich.
        inventario (Inventario): El inventario a mostrar.
    """
    if not inventario:
        console.print("[yellow]El inventario está vacío.[/yellow]")
        return

    table = Table(title="Inventario Actual", title_style="bold green")
    table.add_column("ID", style="cyan")
    table.add_column("Producto", style="magenta")
    table.add_column("Cantidad", style="blue", justify="right")
    table.add_column("Precio Unit.", style="yellow", justify="right")

    for item in inventario:
        table.add_row(
            str(item["id"]),
            item["nombre"],
            str(item["cantidad"]),
            f"${item['precio']:.2f}",
        )

    console.print(table)


# --- Aplicación Principal ---


def main():
    """
    Función principal que ejecuta el menú del gestor de inventario.
    """
    console = Console()
    console.print(
        "[bold blue]¡Bienvenido al Gestor de Inventario (con JSON)![/bold blue]"
    )

    # 1. Carga inicial
    inventario_actual = cargar_inventario()

    while True:
        console.print("\n[cyan]Opciones:[/cyan]")
        console.print("1. [green]Agregar[/green] producto")
        console.print("2. [red]Vender[/red] producto")
        console.print("3. [yellow]Mostrar[/yellow] inventario")
        console.print("4. [bold]Salir[/bold] (y guardar)")

        opcion = console.input("[bold]Elige una opción: [/bold]")

        try:
            if opcion == "1":
                nombre = console.input("Nombre del producto: ")
                cantidad = int(console.input("Cantidad a agregar: "))
                precio = float(console.input("Precio unitario: "))
                inventario_actual = agregar_producto(
                    inventario_actual, nombre, cantidad, precio
                )
                # 2. Guardado inmediato
                guardar_inventario(inventario_actual)
                console.print(
                    f"[green]¡Producto '{nombre}' agregado/actualizado![/green]"
                )

            elif opcion == "2":
                nombre = console.input("Nombre del producto a vender: ")
                cantidad = int(console.input("Cantidad a vender: "))
                inventario_actual = vender_producto(inventario_actual, nombre, cantidad)
                # 2. Guardado inmediato
                guardar_inventario(inventario_actual)
                console.print(
                    f"[green]¡Venta de {cantidad} x '{nombre}' registrada![/green]"
                )

            elif opcion == "3":
                mostrar_inventario_rich(console, inventario_actual)

            elif opcion == "4":
                # 3. Guardado final (por si acaso) y salida
                guardar_inventario(inventario_actual)
                console.print(
                    "[bold blue]Inventario guardado. ¡Hasta pronto![/bold blue]"
                )
                break

            else:
                console.print(f"[red]Opción '{opcion}' no válida.[/red]")

        except ValueError as e:
            # Captura errores de conversión (int/float) o de lógica (stock)
            console.print(f"[red]Error: {e}[/red]")
        except Exception as e:
            console.print(f"[bold red]Error inesperado: {e}[/bold red]")


if __name__ == "__main__":
    main()
