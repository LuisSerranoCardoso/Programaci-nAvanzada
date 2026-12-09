from typing import List
from book import Book


class User:
    """Representa un usuario y los libros que tiene prestados."""

    def __init__(self, nombre: str, identificador: str) -> None:
        """Inicializa un usuario sin préstamos."""
        self.__nombre = nombre
        self.__id = identificador
        self.__libros_prestados: List[Book] = []

    @property
    def nombre(self) -> str:
        """Devuelve el nombre."""
        return self.__nombre

    @property
    def id(self) -> str:
        """Devuelve el identificador."""
        return self.__id

    @property
    def libros_prestados(self) -> List[Book]:
        """Devuelve la lista de libros prestados."""
        return self.__libros_prestados

    def __str__(self) -> str:
        """Devuelve todos los datos del usuario como texto."""
        libros = "; ".join(str(libro) for libro in self.libros_prestados)
        return (f"Nombre: {self.nombre} | ID: {self.id} | "
                f"Libros prestados: {libros or 'Ninguno'}")

