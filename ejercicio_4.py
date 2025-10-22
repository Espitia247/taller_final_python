"""
Módulo que implementa una función de orden superior para
validar listas de datos de forma genérica.
"""

from typing import Any, Callable, List


def aplicar_validador(datos: List[Any], validador: Callable[[Any], bool]) -> List[Any]:
    """
    Filtra una lista de datos aplicando una función validadora.

    Es una función de orden superior porque recibe otra
    función (validador) como argumento.

    Args:
        datos (List[Any]): La lista de elementos a validar.
        validador (Callable[[Any], bool]): La función que se aplicará
                                         a cada elemento. Debe devolver
                                         True si el elemento es válido
                                         y False si no lo es.

    Returns:
        List[Any]: Una nueva lista solo con los elementos que
                   pasaron la validación.
    """
    # Usamos una List Comprehension para una implementación
    # elegante y eficiente.
    return [item for item in datos if validador(item)]


# --- Funciones de Validación (Ejemplos) ---


def es_email_valido(email: str) -> bool:
    """
    Validador simple que comprueba si un string parece un email.
    (Debe contener un '@' y un '.' en el dominio).

    Args:
        email (str): El string a validar.

    Returns:
        bool: True si es un email válido, False en caso contrario.
    """
    if not isinstance(email, str):
        return False

    try:
        # Separamos usuario y dominio
        usuario, dominio = email.split("@")
        # Verificamos que haya usuario y que haya un punto en el dominio
        if usuario and "." in dominio:
            return True
    except ValueError:
        # Falla si no hay '@'
        return False

    return False


def es_mayor_a_10(numero: int) -> bool:
    """
    Validador simple que comprueba si un número es mayor que 10.

    Args:
        numero (int): El número a validar.

    Returns:
        bool: True si es > 10, False en caso contrario.
    """
    if not isinstance(numero, (int, float)):
        return False
    return numero > 10


def main():
    """
    Función principal para demostrar el validador genérico.
    """
    print("--- Demostración del Validador Genérico ---")

    lista_numeros = [5, 11, 9, 20, 10, "no-es-numero"]
    lista_emails = ["test@test.com", "invalido.com", "otro@valido.es", "sin@punto", 123]

    # 1. Aplicamos el validador de números
    numeros_validos = aplicar_validador(lista_numeros, es_mayor_a_10)
    print(f"\nNúmeros mayores a 10: {numeros_validos}")

    # 2. Aplicamos el validador de emails
    emails_validos = aplicar_validador(lista_emails, es_email_valido)
    print(f"Emails válidos: {emails_validos}")


if __name__ == "__main__":
    main()
