from paciente import Paciente


class Infantil(Paciente):
    """Representa un paciente infantil."""

    def __init__(self, identif: str, edad: int, sexo: str) -> None:
        """Inicializa los datos y comprueba la edad."""
        super().__init__(identif)
        if isinstance(edad, bool) or not isinstance(edad, int):
            raise TypeError('La edad debe ser un entero.')
        if edad < 0:
            raise ValueError('La edad no puede ser negativa.')
        self.__edad = edad
        self.__sexo = sexo

    def tipo(self) -> str:
        """Devuelve el tipo del paciente."""
        return 'Es infantil'

    def es_varon(self) -> bool:
        """Indica si el sexo introducido es masculino."""
        return self.__sexo.strip().casefold() == 'masculino'
