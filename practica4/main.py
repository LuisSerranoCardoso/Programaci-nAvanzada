from modelo import Empleado, Cliente, RegistroDiario
from time_management import Time
from utils import leer_int, leer_cadena, crear_menu


def main() -> None:
    """Gestiona el registro diario de empleados y clientes."""
    registro = RegistroDiario()

    opciones = [
        "Introducir empleado",
        "Introducir cliente",
        "Buscar por nombre y edad",
        "Mostrar registro diario",
        "Mostrar empleados",
        "Visualizar persona por índice",
        "Combinar registros diarios",
        "Salir",
    ]

    while True:
        opcion = crear_menu(opciones)

        if opcion == 1:
            nombre = leer_cadena("Nombre: ")
            edad = leer_int("Edad: ")

            horas = leer_int("Hora de nacimiento: ")
            minutos = leer_int("Minutos: ")
            segundos = leer_int("Segundos: ")
            formato = leer_cadena("Formato (AM, PM o 24 HOURS): ")

            nacio = Time()

            if not nacio.set_time(horas, minutos, segundos, formato):
                print("Hora de nacimiento no válida.")
                continue

            categoria = leer_cadena("Categoría: ")
            antiguedad = leer_int("Años de antigüedad: ")

            empleado = Empleado(
                nombre, edad, nacio, categoria, antiguedad
            )
            registro.agregar_persona(empleado)

            print("Empleado añadido al registro.")

        elif opcion == 2:
            nombre = leer_cadena("Nombre: ")
            edad = leer_int("Edad: ")

            horas = leer_int("Hora de nacimiento: ")
            minutos = leer_int("Minutos: ")
            segundos = leer_int("Segundos: ")
            formato = leer_cadena("Formato (AM, PM o 24 HOURS): ")

            nacio = Time()

            if not nacio.set_time(horas, minutos, segundos, formato):
                print("Hora de nacimiento no válida.")
                continue

            dni = leer_cadena("DNI: ")

            cliente = Cliente(nombre, edad, nacio, dni)
            registro.agregar_persona(cliente)

            print("Cliente añadido al registro.")

        elif opcion == 3:
            nombre = leer_cadena("Nombre que desea buscar: ")
            edad = leer_int("Edad: ")
            encontrado = False

            for persona in registro:
                if persona.nombre == nombre and persona.edad == edad:
                    encontrado = True

                    if RegistroDiario.es_empleado(persona):
                        print("\nTipo: Empleado")
                    else:
                        print("\nTipo: Cliente")

                    persona.visualizar()

            if not encontrado:
                print("No se encontró ninguna persona con esos datos.")

        elif opcion == 4:
            registro.visualizar_registro()

        elif opcion == 5:
            registro.visualizar_empleados()

        elif opcion == 6:
            indice = leer_int("Índice de la persona (desde 0): ")

            if indice < 0:
                print("Índice fuera de los límites del registro.")
                continue

            try:
                persona = registro[indice]
            except IndexError:
                print("Índice fuera de los límites del registro.")
            else:
                persona.visualizar()

        elif opcion == 7:
            otro_registro = RegistroDiario()

            hora_empleado = Time()
            hora_empleado.set_time(8, 30, 0, "AM")

            hora_cliente = Time()
            hora_cliente.set_time(10, 15, 0, "AM")

            empleado = Empleado(
                "Ana", 30, hora_empleado, "Técnica", 5
            )
            cliente = Cliente(
                "Luis", 24, hora_cliente, "12345678Z"
            )

            otro_registro.agregar_persona(empleado)
            otro_registro.agregar_persona(cliente)

            registro = registro + otro_registro

            print("Registros combinados.")
            registro.visualizar_registro()

        elif opcion == 8:
            break


if __name__ == "__main__":
    main()
