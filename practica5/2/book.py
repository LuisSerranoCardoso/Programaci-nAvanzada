class Book:
    """Representa un libro y su estado de préstamo."""

    def __init__(self, titulo: str, autor: str, isbn: str) -> None:
        """Inicializa un libro no prestado."""
        self.__titulo = titulo
        self.__autor = autor
        self.__isbn = isbn
        self.__prestado = False

    @property
    def titulo(self) -> str:
        """Devuelve el título."""
        return self.__titulo

    @titulo.setter
    def titulo(self, valor: str) -> None:
        """Modifica el título."""
        self.__titulo = valor

    @property
    def autor(self) -> str:
        """Devuelve el autor."""
        return self.__autor

    @autor.setter
    def autor(self, valor: str) -> None:
        """Modifica el autor."""
        self.__autor = valor

    @property
    def isbn(self) -> str:
        """Devuelve el identificador de solo lectura."""
        return self.__isbn

    @property
    def prestado(self) -> bool:
        """Indica si el libro está prestado."""
        return self.__prestado

    @prestado.setter
    def prestado(self, valor: bool) -> None:
        """Modifica el estado de préstamo."""
        self.__prestado = valor

    def __str__(self) -> str:
        """Devuelve todos los datos del libro como texto."""
        estado = "Prestado" if self.prestado else "Disponible"
        return (f"Título: {self.titulo} | Autor: {self.autor} | "
                f"ISBN: {self.isbn} | Estado: {estado}")

