class PeriodoCompletoError(Exception):
    """Indica que un periodo no admite más citas."""


class SinPacientesError(Exception):
    """Indica que no quedan pacientes citados en un periodo."""
