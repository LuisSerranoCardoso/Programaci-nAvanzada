from typing import List

def leer_float(mensaje: str = "Introduce un número decimal: ") -> float:
    """Solicita un número decimal hasta recibir una entrada válida."""
    if not isinstance(mensaje, str):
        raise TypeError("El mensaje debe ser una cadena de texto")

    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Entrada no válida. Usa un número con punto decima.")

def leer_int(mensaje: str = "Introduce un número entero: ") -> int:
    """Solicita un número entero hasta recibir una entrada válida."""
    if not isinstance(mensaje, str):
        raise TypeError("El mensaje debe ser una cadena de texto.")

    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Entrada no válida. Usa un número entero.")

def crear_menu(opciones_menu: List[str]) -> int:
    """Muestra un menú y solicita una opción válida."""
    if not isinstance(opciones_menu, list):
        raise TypeError("Las opciones deben estar en una lista.")

    for texto in opciones_menu:
        if not isinstance(texto, str):
            raise TypeError("Cada opción debe ser una cadena de texto.")

    if not opciones_menu:
        raise ValueError("El menú debe contener al menos una opción.")

    for numero, texto in enumerate(opciones_menu, start=1):
        print(f"{numero}. {texto}")

    while True:
        opcion = leer_int("Selecciona una opción: ")

        if 1 <= opcion <= len(opciones_menu):
            return opcion

        print("Opción fuera de rango.")

def leer_cadena(mensaje: str) -> str:
    """Solicita una cadena que no esté vacía ni contenga solo espacios."""
    if not isinstance(mensaje, str):
        raise TypeError("El mensaje debe ser una cadena de texto.")

    while True:
        texto = input(mensaje).strip()

        if texto:
            return texto

        print("La entrada no puede estar vacía.")
