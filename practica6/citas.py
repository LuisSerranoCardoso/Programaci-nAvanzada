from typing import Dict
from paciente import Paciente
from excepciones import PeriodoCompletoError, SinPacientesError


class Citas:
    """Gestiona los pacientes de un periodo en orden de llegada."""
    citas_por_periodo = 5

    def __init__(self, hora: str) -> None:
        """Inicializa un periodo sin pacientes citados."""
        self.__hora = hora
        self.__pacientes_citados: Dict[str, Paciente] = {}

    @property
    def hora(self) -> str:
        """Devuelve la hora del periodo."""
        return self.__hora

    def anadir_paciente(self, paciente: Paciente) -> None:
        """Añade al paciente al final, si no está citado y queda cupo."""
        if not isinstance(paciente, Paciente):
            raise TypeError('Debe proporcionar un paciente.')
        if paciente.identif in self.__pacientes_citados:
            raise ValueError('El paciente ya está citado en este periodo.')
        if self.num_pacientes_citados() >= self.citas_por_periodo:
            raise PeriodoCompletoError('El periodo está completo.')
        self.__pacientes_citados[paciente.identif] = paciente

    def siguiente_paciente(self) -> Paciente:
        """Extrae el primer paciente añadido: orden FIFO."""
        if not self.__pacientes_citados:
            raise SinPacientesError('No hay pacientes citados en este periodo.')
        primer_id = next(iter(self.__pacientes_citados))
        return self.__pacientes_citados.pop(primer_id)

    def num_pacientes_citados(self) -> int:
        """Devuelve el número de pacientes pendientes del periodo."""
        return len(self.__pacientes_citados)

    @classmethod
    def asignar_citas_por_periodo(cls, n: int) -> None:
        """Establece un cupo positivo común a los periodos."""
        if isinstance(n, bool) or not isinstance(n, int):
            raise TypeError('El cupo debe ser un entero.')
        if n <= 0:
            raise ValueError('El cupo debe ser mayor que cero.')
        cls.citas_por_periodo = n
