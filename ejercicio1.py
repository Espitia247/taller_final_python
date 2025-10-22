"""
Módulo para calcular e interpretar el Índice de Masa Corporal (IMC).
"""


def calcular_imc(peso: float, altura: float) -> float:
    """
    Calcula el Índice de Masa Corporal (IMC) de una persona.

    Args:
        peso (float): El peso de la persona en kilogramos.
        altura (float): La altura de la persona en metros.

    Returns:
        float: El valor del IMC calculado.

    Raises:
        ValueError: Si la altura o el peso son menores o iguales a cero.
    """
    if peso <= 0 or altura <= 0:
        raise ValueError("El peso y la altura deben ser valores positivos.")
    return peso / (altura**2)


def interpretar_imc(imc: float) -> str:
    """
    Interpreta un valor de IMC y devuelve una categoría descriptiva.

    Args:
        imc (float): El valor del Índice de Masa Corporal.

    Returns:
        str: La interpretación textual del IMC.
    """
    if imc < 18.5:
        return "Bajo peso"
    elif 18.5 <= imc < 25:
        return "Peso normal"
    elif 25 <= imc < 30:
        return "Sobrepeso"
    else:
        return "Obesidad"


def main():
    """
    Función principal que orquesta la aplicación de calculadora de IMC.

    Pide al usuario su peso y altura, calcula el IMC, lo interpreta
    y muestra el resultado final.
    """
    print("--- Calculadora de Índice de Masa Corporal (IMC) ---")
    try:
        # Solicitud y validación de datos
        peso_usuario = float(input("Introduce tu peso en kilogramos (ej: 70.5): "))
        altura_usuario = float(input("Introduce tu altura en metros (ej: 1.75): "))

        # Llamadas a las funciones de lógica
        imc_calculado = calcular_imc(peso_usuario, altura_usuario)
        interpretacion = interpretar_imc(imc_calculado)

        # Presentación de resultados
        print(f"\nTu IMC es: {imc_calculado:.2f}")
        print(f"Interpretación: {interpretacion}")

    except ValueError as e:
        # Manejo de errores de entrada (letras en lugar de números o valores 0)
        print(f"\nError: Datos no válidos. {e}")
    except ZeroDivisionError:
        # Este error es capturado por nuestra validación en calcular_imc,
        # pero es buena práctica estar consciente de él.
        print("\nError: La altura no puede ser cero.")


if __name__ == "__main__":
    main()
