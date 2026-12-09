from book import Book
from user import User
from library import Library
from utils import generar_id, leer_cadena, crear_menu


def main() -> None:
    """Ejecuta el menú de gestión de la biblioteca."""
    biblioteca = Library()
    opciones = [
        "Añadir libro",
        "Eliminar libro",
        "Registrar usuario",
        "Realizar préstamo",
        "Realizar devolución",
        "Mostrar todos los libros",
        "Buscar por título",
        "Buscar por autor",
        "Salir",
    ]

    while True:
        print("\n--- BIBLIOTECA ---")
        opcion = crear_menu(opciones)

        try:
            if opcion == 1:
                titulo = leer_cadena("Título: ")
                autor = leer_cadena("Autor: ")
                isbn = generar_id()
                libro = Book(titulo, autor, isbn)
                biblioteca.agregar_libro(libro)
                print(f"Libro añadido. Identificador (ISBN): {isbn}")

            elif opcion == 2:
                isbn = leer_cadena("ISBN del libro: ")
                biblioteca.eliminar_libro(isbn)
                print("Libro eliminado.")

            elif opcion == 3:
                nombre = leer_cadena("Nombre del usuario: ")
                identificador = generar_id()
                usuario = User(nombre, identificador)
                biblioteca.registrar_usuario(usuario)
                print(usuario)

            elif opcion == 4:
                isbn = leer_cadena("ISBN del libro: ")
                id_usuario = leer_cadena("ID del usuario: ")
                biblioteca.prestar_libro(isbn, id_usuario)
                print("Préstamo realizado.")

            elif opcion == 5:
                isbn = leer_cadena("ISBN del libro: ")
                id_usuario = leer_cadena("ID del usuario: ")
                biblioteca.devolver_libro(isbn, id_usuario)
                print("Devolución realizada.")

            elif opcion == 6:
                biblioteca.mostrar_libros()

            elif opcion == 7:
                texto = leer_cadena("Parte del título: ")
                resultados = biblioteca.buscar_por_titulo(texto)
                if not resultados:
                    print("No se encontraron libros.")
                for libro in resultados:
                    print(libro)

            elif opcion == 8:
                texto = leer_cadena("Parte del autor: ")
                resultados = biblioteca.buscar_por_autor(texto)
                if not resultados:
                    print("No se encontraron libros.")
                for libro in resultados:
                    print(libro)

            elif opcion == 9:
                break

        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()

