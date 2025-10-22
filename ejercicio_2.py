"""
Módulo para la creación de perfiles de usuario flexibles.
"""



def crear_perfil(
        nombre: str,
        edad: int,
        *hobbies: str,
        **redes_sociales: str
) -> str:
    """
    Genera un perfil de usuario formateado con datos básicos,
    hobbies ilimitados y redes sociales ilimitadas.

    Args:
        nombre (str): Nombre obligatorio del usuario.
        edad (int): Edad obligatoria del usuario.
        *hobbies (str): Tupla de hobbies (argumentos posicionales variables).
        **redes_sociales (str): Diccionario de redes sociales
                               (argumentos de palabra clave variables).
                               Ej: twitter="@usuario", linkedin="/usuario"

    Returns:
        str: Un string multi-línea con el perfil completo.
    """
    # Iniciar el perfil con la información básica
    perfil = "--- Perfil de Usuario ---\n"
    perfil += f"Nombre: {nombre}\n"
    perfil += f"Edad: {edad}\n"

    # Añadir hobbies si existen
    if hobbies:
        perfil += "\nHobbies:\n"
        for i, hobbie in enumerate(hobbies, 1):
            perfil += f"  {i}. {hobbie}\n"

    # Añadir redes sociales si existen
    if redes_sociales:
        perfil += "\nRedes Sociales:\n"
        for red, usuario in redes_sociales.items():
            perfil += f"  - {red.capitalize()}: {usuario}\n"

    return perfil


def main():
    """
    Función principal para demostrar la creación de perfiles.
    """
    # Caso 1: Perfil completo
    perfil_1 = crear_perfil(
        "Ana",
        28,
        "Leer", "Senderismo", "Programar",
        twitter="@ana_dev",
        linkedin="/in/anagarcia"
    )
    print(perfil_1)

    # Caso 2: Perfil solo con datos obligatorios
    perfil_2 = crear_perfil("Carlos", 45)
    print(perfil_2)

    # Caso 3: Perfil solo con hobbies
    perfil_3 = crear_perfil("Luis", 22, "Videojuegos", "Surf")
    print(perfil_3)


if __name__ == "__main__":
    main()
