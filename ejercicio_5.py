"""
Módulo para demostrar el uso de variables globales.

ADVERTENCIA: El uso de variables globales (especialmente
modificarlas) generalmente se considera una mala práctica
porque puede llevar a código difícil de depurar y mantener
(efectos secundarios inesperados).

Este ejercicio es puramente demostrativo del 'scope'.
"""

# 1. Variable global definida en el scope del módulo
TASA_IVA = 0.19


def calcular_iva(precio_base: float) -> float:
    """
    Calcula el valor del IVA basado en la TASA_IVA global.

    Esta función *lee* la variable global, lo cual no
    requiere ninguna palabra clave especial.

    Args:
        precio_base (float): El precio sin impuestos.

    Returns:
        float: El valor del impuesto (IVA).
    """
    # Python busca TASA_IVA en el scope local, no la encuentra,
    # y automáticamente la busca en el scope global.
    return precio_base * TASA_IVA


def actualizar_tasa_iva(nueva_tasa: float) -> None:
    """
    Modifica el valor de la variable global TASA_IVA.

    Para *modificar* (asignar un nuevo valor) una variable
    global desde un scope local, se debe usar la palabra
    clave 'global'.

    Args:
        nueva_tasa (float): El nuevo valor para la tasa (ej: 0.21).
    """
    # 3. 'global' le dice a Python que TASA_IVA no es
    # una variable nueva de esta función, sino que nos
    # referimos a la variable global del módulo.
    global TASA_IVA
    TASA_IVA = nueva_tasa
    print(f"\n*** ¡La TASA_IVA ha sido actualizada a {nueva_tasa}! ***")


def main():
    """
    Función principal para demostrar el cambio de estado global.
    """
    precio_producto = 100.0

    print("--- Demostración de Scope Global ---")

    # 4. Demostración ANTES del cambio
    print(f"Tasa de IVA actual: {TASA_IVA}")
    iva_calculado_1 = calcular_iva(precio_producto)
    print(f"IVA para {precio_producto}: {iva_calculado_1}")

    # 4. Llamada a la función que modifica el estado global
    actualizar_tasa_iva(0.21)  # Cambiamos al 21%

    # 4. Demostración DESPUÉS del cambio
    print(f"\nTasa de IVA actual: {TASA_IVA}")
    iva_calculado_2 = calcular_iva(precio_producto)
    print(f"IVA para {precio_producto} (con nueva tasa): {iva_calculado_2}")


if __name__ == "__main__":
    main()
