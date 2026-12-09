from typing import Optional
from time_management import Time
from typing import Optional, List

class Ficha:
    """Representa los datos comunes de una persona."""

    def __init__(self, nombre: str= "", edad: int = 0, nacio: Optional[Time] = None,) -> None:
        """Inicializa los datos y la hora de nacimiento."""
        self.__nombre = nombre
        self.__edad = edad

        if nacio is None:
            nacio = Time()
            nacio.set_time(12, 0, 0, "AM")

        self.__nacio = nacio

    @property
    def nombre(self) -> str:
        """Devuelve el nombre de la persona."""
        return self.__nombre

    @nombre.setter
    def nombre(self, nuevo_nombre: str) -> None:
        """Modifica el nombre de la persona."""
        self.__nombre = nuevo_nombre

    @property
    def edad(self) -> int:
        """Devuelve la edad de la persona."""
        return self.__edad

    @edad.setter
    def edad(self, nueva_edad: int) -> None:
        """Modifica la edad de la persona."""
        self.__edad = nueva_edad

    @property
    def nacio(self) -> Time:
        """Devuelve la hora de nacimiento de la persona."""
        return self.__nacio

    @nacio.setter
    def nacio(self, nueva_hora: Time) -> None:
        """Modifica la hora de nacimiento de la persona."""
        self.__nacio = nueva_hora

    def visualizar(self) -> None:
        """Muestra los datos de la persona."""
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad}")
        print(
                f"Hora de nacimiento: "
                f"{self.nacio.hours:02d}:"
                f"{self.nacio.minutes:02d}:"
                f"{self.nacio.seconds:02d} "
                f"{self.nacio.time_format}"
        )

class Empleado(Ficha):
    """Representa un empleado con sus datos personales y laborales."""

    def __init__(self, nombre: str, edad: int, nacio: Time, categoria: str, antiguedad: int) -> None:
        """Inicializa los datos personales y laborales del empleado"""
        super().__init__(nombre, edad, nacio)

        self.__categoria = categoria
        self.__antiguedad = antiguedad

    @property
    def categoria(self) -> str:
        """Devuelve la categoria del empleado."""
        return self.__categoria

    @categoria.setter
    def categoria(self, nueva_categoria: str) -> None:
        """Modifica la categoría del empleado"""
        self.__categoria = nueva_categoria

    @property
    def antiguedad(self) -> int:
        """Devuelve la antiguedad del empleado."""
        return self.__antiguedad

    @antiguedad.setter
    def antiguedad(self, nueva_antiguedad: int) -> None:
        """Modifica la antiguedad del empleado"""
        self.__antiguedad = nueva_antiguedad

    def visualizar(self) -> None:
        """Muestra los datos personales y laborales del empleado."""
        super().visualizar()
        print(f"Categoría: {self.categoria}")
        print(f"Antigüedad: {self.antiguedad} años")

class Cliente(Ficha):
    """Representa un cliente con sus datos personales y DNI."""
    def __init__(self, nombre: str, edad: int, nacio: Time, dni: str) -> None:
        """Inicializa los datos personales y DNI de un cliente."""
        super().__init__(nombre, edad, nacio)
        self.__dni = dni

    @property
    def dni(self) -> str:
        """Devuelve el DNI del cliente"""
        return self.__dni

    @dni.setter
    def dni(self, nuevo_dni: str) -> None:
        """Modifica el DNI del cliente"""
        self.__dni = nuevo_dni

    def __eq__(self, otro: object) -> bool:
        """Compara dos clientes por su nombre y edad."""
        if not isinstance(otro, Cliente):
            return NotImplemented

        return self.nombre == otro.nombre and self.edad == otro.edad

    def visualizar(self) -> None:
        """Muestra los datos personales y el DNI del cliente."""
        super().visualizar()
        print(f"DNI: {self.dni}")

class RegistroDiario:
    """Gestiona las personas registradas durante el día."""
    def __init__(self) -> None:
        """Inicializa un registro sin personas."""
        self.__personas: List[Ficha] = []

    def agregar_persona(self, persona: Ficha) -> None:
        """Añade un empleado o cliente al registro."""
        if not isinstance(persona, (Empleado, Cliente)):
            raise TypeError("Solo se pueden registrar empleados o clientes.")

        self.__personas.append(persona)

    def visualizar_registro(self) -> None:
        """Muestra los datos de todas las personas registradas."""
        for persona in self.__personas:
            persona.visualizar()

    def visualizar_empleados(self) -> None:
        """Muestra únicamente los empleados del registro."""
        for persona in self.__personas:
            if RegistroDiario.es_empleado(persona):
                persona.visualizar()

    @staticmethod
    def es_empleado(persona: Ficha) -> bool:
        """Indica si la persona es un empleado."""
        return isinstance(persona, Empleado)

    def __getitem__(self, indice: int) -> Ficha:
        """Devuelve la persona situada en el índice indicado."""
        return self.__personas[indice]

    def __add__(self, otro: "RegistroDiario") -> "RegistroDiario":
        """Devuelve un nuevo registro con las personas de ambos."""
        if not isinstance(otro, RegistroDiario):
            return NotImplemented

        nuevo = RegistroDiario()
        nuevo.__personas = self.__personas + otro.__personas
        return nuevo
