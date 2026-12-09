from typing import Callable

add = lambda *args: sum(args)
subtract = lambda a, b: a - b
multiply = lambda a, b: a * b
divide = lambda a, b: a / b

def operation_logger(func):
    """Registra la operación, sus argumentos y su resultado."""
    def wrapper(operation, *args, **kwargs):
        nombres = {
            add: "suma",
            subtract: "resta",
            multiply: "multiplicación",
            divide: "división",
        }

        nombre = nombres.get(operation, "operación")
        print(f"Operación: {nombre}")
        print(f"Argumentos posicionales: {args}")
        print(f"Argumentos con nombre: {kwargs}")

        resultado = func(operation, *args, **kwargs)

        print(f"Resultado: {resultado}")
        return resultado

    return wrapper

@operation_logger
def math_operation(operation: Callable[..., float], *args: float, **kwargs: float) -> float:
    """Ejecuta la operación con los argumentos recibidos."""
    return operation(*args, **kwargs)

if __name__ == "__main__":
    pruebas = [
        (add, (5, 3)),
        (subtract, (10, 4)),
        (multiply, (2, 6)),
        (divide, (15, 3)),
        (divide, (10, 0)),
        (add, (1, 2, 3, 4, 5)),
    ]

    for operacion, argumentos in pruebas:
        print(f"\nOPERACION: \n")

        try:
            math_operation(operacion, *argumentos)
        except ZeroDivisionError:
            print("Error: no se puede dividir entre cero.")
