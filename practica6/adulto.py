from paciente import Paciente


class Adulto(Paciente):
    """Representa un paciente adulto."""

    def __init__(self, identif: str, en_activo: bool) -> None:
        """Inicializa el identificador y la situación laboral."""
        super().__init__(identif)
        if not isinstance(en_activo, bool):
            raise TypeError('La situación en activo debe ser un booleano.')
        self.__en_activo = en_activo

    def tipo(self) -> str:
        """Devuelve el tipo del paciente."""
        return 'Es adulto'

    def esta_activo(self) -> bool:
        """Indica si el adulto se encuentra en activo."""
        return self.__en_activo
