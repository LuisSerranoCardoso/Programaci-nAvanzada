from typing import List
from medico import Medico


class Ambulatorio:
    """Agrupa los médicos de un centro de salud."""

    def __init__(self, nombre: str) -> None:
        """Inicializa un centro sin médicos."""
        self.__nombre = nombre
        self.__medico: List[Medico] = []

    @property
    def nombre(self) -> str:
        """Devuelve el nombre del centro."""
        return self.__nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        """Modifica el nombre del centro."""
        self.__nombre = valor

    def anadir_medico(self, medico: Medico) -> None:
        """Añade un médico cuyo identificador no esté registrado."""
        if not isinstance(medico, Medico):
            raise TypeError('Debe proporcionar un médico.')
        if any((actual.identif == medico.identif for actual in self.__medico)):
            raise ValueError('Ya existe un médico con ese identificador.')
        self.__medico.append(medico)

    def obtener_medico(self, i: int) -> Medico:
        """Devuelve el médico de un índice no negativo válido."""
        if i < 0 or i >= self.num_medicos():
            raise IndexError('Índice de médico fuera de rango.')
        return self.__medico[i]

    def num_medicos(self) -> int:
        """Devuelve el número de médicos registrados."""
        return len(self.__medico)
