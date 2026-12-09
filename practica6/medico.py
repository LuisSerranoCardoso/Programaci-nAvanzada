import re
from typing import Dict, List, Optional
from paciente import Paciente
from citas import Citas
from excepciones import PeriodoCompletoError, SinPacientesError


class Medico:
    """Gestiona los pacientes y las citas de un médico."""
    hora_periodo: List[str] = [f'{hora:02d}:{minuto:02d}' for hora in range(24) for minuto in (0, 30)]

    def __init__(self, identif: str, nombre: str, horario: str) -> None:
        """Inicializa sus pacientes y periodos según el horario."""
        self.__identif = identif
        self.__nombre = nombre
        self.__pacientes: Dict[str, Paciente] = {}
        self.__periodos: List[Citas] = []
        self.__horario = ''
        self.horario = horario

    @property
    def identif(self) -> str:
        """Devuelve el identificador de solo lectura."""
        return self.__identif

    @property
    def nombre(self) -> str:
        """Devuelve el nombre."""
        return self.__nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        """Modifica el nombre."""
        self.__nombre = valor

    @property
    def horario(self) -> str:
        """Devuelve el horario de consulta."""
        return self.__horario

    @horario.setter
    def horario(self, valor: str) -> None:
        """Valida y actualiza el horario sin borrar citas pendientes."""
        if not isinstance(valor, str):
            raise TypeError('El horario debe ser una cadena.')
        patron = '([0-9]{2}):([0-9]{2})-([0-9]{2}):([0-9]{2})'
        coincidencia = re.fullmatch(patron, valor)
        if coincidencia is None:
            raise ValueError('Utilice el formato hh:mm-hh:mm.')
        (hi, mi, hf, mf) = map(int, coincidencia.groups())
        if not (0 <= hi <= 23 and mi in (0, 30)):
            raise ValueError('La hora inicial debe ser válida, con minutos 00 o 30.')
        if not (0 <= hf <= 23 and mf in (0, 30) or (hf == 24 and mf == 0)):
            raise ValueError('La hora final debe ser válida, con minutos 00 o 30.')
        inicio = hi * 60 + mi
        fin = hf * 60 + mf
        if inicio >= fin:
            raise ValueError('El horario debe terminar después de empezar, el mismo día.')
        if valor == self.__horario:
            return
        if self.total_pacientes_citados() > 0:
            raise ValueError('No se puede cambiar el horario con citas pendientes.')
        nuevos_periodos = [Citas(self.hora_periodo[minutos // 30]) for minutos in range(inicio, fin, 30)]
        self.__horario = valor
        self.__periodos = nuevos_periodos

    def anadir_paciente(self, paciente: Paciente) -> None:
        """Da de alta al paciente usando su identificador como clave."""
        if not isinstance(paciente, Paciente):
            raise TypeError('Debe proporcionar un paciente.')
        if paciente.identif in self.__pacientes:
            raise ValueError('El paciente ya está dado de alta en este médico.')
        self.__pacientes[paciente.identif] = paciente

    def obtener_paciente(self, id_paciente: str) -> Optional[Paciente]:
        """Devuelve al paciente o None si no está asignado al médico."""
        return self.__pacientes.get(id_paciente)

    def anadir_cita_paciente(self, hora: str, id_paciente: str) -> bool:
        """Intenta citar a un paciente asignado en un periodo válido."""
        paciente = self.obtener_paciente(id_paciente)
        if paciente is None:
            return False
        for periodo in self.__periodos:
            if periodo.hora == hora:
                try:
                    periodo.anadir_paciente(paciente)
                except (PeriodoCompletoError, ValueError):
                    return False
                return True
        return False

    def siguiente_cita(self) -> str:
        """Atiende por hora del periodo y por orden FIFO dentro de él."""
        for periodo in self.__periodos:
            try:
                paciente = periodo.siguiente_paciente()
            except SinPacientesError:
                continue
            return f'Paciente {paciente.identif} atendido a las {periodo.hora}. {paciente.tipo()}.'
        return 'No existen más citas pendientes para este médico.'

    def num_periodos(self) -> int:
        """Devuelve el número de periodos del horario."""
        return len(self.__periodos)

    def num_pacientes(self) -> int:
        """Devuelve el número de pacientes asignados al médico."""
        return len(self.__pacientes)

    def total_pacientes_citados(self) -> int:
        """Suma los pacientes pendientes en todos los periodos."""
        return sum((periodo.num_pacientes_citados() for periodo in self.__periodos))

    def periodos_disponibles(self) -> List[str]:
        """Permite al menú mostrar las franjas que todavía tienen cupo."""
        return [periodo.hora for periodo in self.__periodos if periodo.num_pacientes_citados() < periodo.citas_por_periodo]
