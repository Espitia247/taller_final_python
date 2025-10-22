"""
Módulo para demostrar el uso de List y Dictionary Comprehensions
para analizar un texto.
"""

from typing import Dict, List


def analizar_texto_con_comprehensions(texto: str) -> Dict[str, int]:
    """
    Analiza un texto largo usando comprehensions.

    1. Filtra el texto para obtener palabras > 5 letras (en mayúsculas).
    2. Crea un diccionario contando la longitud de esas palabras filtradas.

    Args:
        texto (str): El string de texto a analizar.

    Returns:
        Dict[str, int]: Un diccionario donde la clave es la palabra
                        en mayúsculas y el valor es su longitud.
                        Ej: {"PALABRA": 7, ...}
    """
    # 1. Limpiamos el texto de puntuación común (opcional pero robusto)
    #    Reemplazamos comas y puntos por nada.
    texto_limpio = texto.replace(",", "").replace(".", "")

    # 2. List Comprehension
    #    [expresion_salida for item in iterable if condicion]
    #
    #    Leemos: "Dame la palabra en mayúsculas (palabra.upper())
    #    por cada palabra en el texto dividido (texto_limpio.split())
    #    solo si la longitud de esa palabra es mayor a 5 (len(palabra) > 5)"
    palabras_largas: List[str] = [
        palabra.upper() for palabra in texto_limpio.split() if len(palabra) > 5
    ]

    # 3. Dictionary Comprehension
    #    {clave: valor for item in iterable}
    #
    #    Leemos: "Crea un diccionario con la palabra como clave (palabra)
    #    y su longitud como valor (len(palabra))
    #    por cada palabra en nuestra lista 'palabras_largas'"
    conteo_longitudes: Dict[str, int] = {
        palabra: len(palabra) for palabra in palabras_largas
    }

    return conteo_longitudes


def main():
    """
    Función principal para demostrar las comprehensions.
    """
    texto_ejemplo = (
        "Este es un texto de ejemplo para el ejercicio de Python. "
        "Utiliza palabras clave como programacion, funcional y SENA. "
        "El objetivo es filtrar estas palabras."
    )

    print("--- Demostración de List/Dict Comprehensions ---")
    print(f"Texto Original:\n{texto_ejemplo}")

    resultado_analisis = analizar_texto_con_comprehensions(texto_ejemplo)

    print("\nDiccionario de palabras (>5 letras) y sus longitudes:")
    print(resultado_analisis)


if __name__ == "__main__":
    main()
