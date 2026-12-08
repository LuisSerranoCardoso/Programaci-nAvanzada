def leer_float(mensaje: str = "Introduce un número decimal: ") -> float:
    """Solicita un número decimal hasta recibir una entrada válida."""
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Entrada no válida. Usa un número con punto decima.")

def leer_int(mensaje: str = "Introduce un número entero: ") -> int:
    """Solicita un número entero hasta recibir una entrada válida."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Entrada no válida. Usa un número entero.")

def crear_menu(opciones_menu: list[str]) -> int:
    """Muestra las opciones y solicita una opción válida."""
    for numero, text in enumerate(opciones_menu, start=1):
        print(f"{numero}. {text}")

    while True:
        opcion = leer_int("\nSelecciona una opción: \n")

        if 1 <= opcion <= len(opciones_menu):
            return opcion

        print("Opción fuera de rango.")
