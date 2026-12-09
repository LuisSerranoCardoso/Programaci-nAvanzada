from typing import Dict, List
from book import Book
from user import User


class Library:
    """Gestiona libros, usuarios y préstamos."""

    def __init__(self) -> None:
        """Inicializa una biblioteca vacía."""
        self.__libros: Dict[str, Book] = {}
        self.__usuarios: Dict[str, User] = {}

    def agregar_libro(self, libro: Book) -> None:
        """Añade un libro con un identificador no registrado."""
        if libro.isbn in self.__libros:
            raise ValueError("Ya existe un libro con ese ISBN.")
        self.__libros[libro.isbn] = libro

    def eliminar_libro(self, isbn: str) -> None:
        """Elimina un libro si existe y no está prestado."""
        if isbn not in self.__libros:
            raise ValueError("El libro no existe.")
        if self.__libros[isbn].prestado:
            raise ValueError("No se puede eliminar un libro prestado.")
        del self.__libros[isbn]

    def registrar_usuario(self, usuario: User) -> None:
        """Registra un usuario con un identificador no registrado."""
        if usuario.id in self.__usuarios:
            raise ValueError("Ya existe un usuario con ese ID.")
        self.__usuarios[usuario.id] = usuario

    def prestar_libro(self, isbn: str, id_usuario: str) -> None:
        """Presta un libro disponible a un usuario registrado."""
        if isbn not in self.__libros:
            raise ValueError("El libro no existe.")
        if id_usuario not in self.__usuarios:
            raise ValueError("El usuario no está registrado.")

        libro = self.__libros[isbn]
        usuario = self.__usuarios[id_usuario]

        if libro.prestado:
            raise ValueError("El libro ya está prestado.")

        usuario.libros_prestados.append(libro)
        libro.prestado = True

    def devolver_libro(self, isbn: str, id_usuario: str) -> None:
        """Devuelve un libro prestado al usuario indicado."""
        if isbn not in self.__libros:
            raise ValueError("El libro no existe.")
        if id_usuario not in self.__usuarios:
            raise ValueError("El usuario no está registrado.")

        libro = self.__libros[isbn]
        usuario = self.__usuarios[id_usuario]

        if libro not in usuario.libros_prestados:
            raise ValueError("Ese usuario no tiene prestado el libro.")

        usuario.libros_prestados.remove(libro)
        libro.prestado = False

    def buscar_por_titulo(self, texto: str) -> List[Book]:
        """Busca coincidencias parciales sin distinguir mayúsculas."""
        return [libro for libro in self.__libros.values()
                if texto.casefold() in libro.titulo.casefold()]

    def buscar_por_autor(self, texto: str) -> List[Book]:
        """Busca coincidencias parciales sin distinguir mayúsculas."""
        return [libro for libro in self.__libros.values()
                if texto.casefold() in libro.autor.casefold()]

    def mostrar_libros(self) -> None:
        """Muestra todos los libros de la biblioteca."""
        if not self.__libros:
            print("La biblioteca no contiene libros.")
        for libro in self.__libros.values():
            print(libro)

