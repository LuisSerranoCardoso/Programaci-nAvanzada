from abc import ABC, abstractmethod


class Paciente(ABC):
    """Clase abstracta común a los pacientes adultos e infantiles."""

    def __init__(self, identif: str) -> None:
        """Guarda el identificador del paciente."""
        self.__identif = identif

    @property
    def identif(self) -> str:
        """Devuelve el identificador de solo lectura."""
        return self.__identif

    @abstractmethod
    def tipo(self) -> str:
        """Devuelve la descripción del tipo de paciente."""
        pass
