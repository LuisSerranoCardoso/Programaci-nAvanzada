from typing import List


def leer_int(mensaje: str) -> int:
    """Solicita un entero hasta recibir una entrada válida."""
    if not isinstance(mensaje, str):
        raise TypeError('El mensaje debe ser una cadena.')
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Entrada no válida. Introduce un número entero.')


def leer_cadena(mensaje: str) -> str:
    """Solicita un texto no vacío."""
    if not isinstance(mensaje, str):
        raise TypeError('El mensaje debe ser una cadena.')
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print('La entrada no puede estar vacía.')


def crear_menu(opciones: List[str]) -> int:
    """Muestra opciones numeradas y devuelve una selección válida."""
    if not isinstance(opciones, list) or not all((isinstance(x, str) for x in opciones)):
        raise TypeError('Debe proporcionar una lista de cadenas.')
    if not opciones:
        raise ValueError('El menú no puede estar vacío.')
    for (numero, texto) in enumerate(opciones, start=1):
        print(f'{numero}. {texto}')
    while True:
        opcion = leer_int('Selecciona una opción: ')
        if 1 <= opcion <= len(opciones):
            return opcion
        print('Opción fuera de rango.')
