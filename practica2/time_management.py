import re

class Time:
    """
    Clase que representa una hora en formato AM/PM o 24 horas

    Atributos de clase:
        TIME_FORMATS    #p. ej.: "AM", "PM", "24 HOURS"
        time_count = 0  # Cuenta el número de objetos Time creados

    Atributos:
        # Los atributos deben ser privados y exponerse mediante property

        hours
        minutes
        seconds
        time_format
    """
    TIME_FORMATS = ("AM", "PM", "24 HOURS")
    time_count = 0

    def __init__(self) -> None:
        """Inicializa y suma el nuevo objeto"""

        self.__hours = 0
        self.__minutes = 0
        self.__seconds = 0
        self.__time_format = "24 HOURS"

        Time.time_count += 1

    def __assign_format(self, time_format: str) -> bool:
        """Asigna el formato si es válido"""
        time_format = time_format.upper()       #Pasamos a mayúsculas

        if time_format in Time.TIME_FORMATS:   #Comprobamos si está dentro de los formatos
            self.__time_format = time_format    #Asignamos el formato en mayúsculas
            return True
        return False

    def __is_24hour_format(self) -> bool:
        """Indica si el objeto usa el formato de 24 horas"""
        return self.__time_format == "24 HOURS"

    def _is_valid_time(self, hours: int, minutes: int, seconds: int) -> bool:
        """Comprueba los rangos según el formato almacenado."""
        if not (0 <= minutes <= 59 and 0 <= seconds <= 59):
            return False

        if self.__is_24hour_format():
            return 0 <= hours <=23

        return 1 <= hours <= 12

    #Método de instancia: modifica los datos de este objeto
    def set_time(self, hours: int, minutes: int, seconds: int, time_format: str) -> bool:
        """Asigna la hora si todos los valores son válidos"""
        previous_format = self.__time_format

        if not self.__assign_format(time_format):
            return False

        if not self._is_valid_time(hours, minutes, seconds):
            self.__time_format = previous_format
            return False

        self.__hours = hours
        self.__minutes = minutes
        self.__seconds = seconds
        return True

    def get_time(self) -> tuple[int, int, int, str]:
        """Devuelve horas, minutos, segundos y el formato"""

        return (self.__hours, self.__minutes, self.__seconds, self.__time_format)

    @classmethod
    def from_string(cls, time_string: str) -> "Time | None":
        """Crea una hora desde una cadena; devuelve None si no es válida."""
        time_string = time_string.upper()

        pattern = r"([0-9]{2}):([0-9]{2}):([0-9]{2}) (AM|PM|24 HOURS)"
        match = re.match(pattern + r"\Z", time_string)

        if match is None:
            print("Formato de cadena no válido.")
            return None

        hours = int(match.group(1))
        minutes = int(match.group(2))
        seconds = int(match.group(3))
        time_format = match.group(4)

        new_time = cls()

        if new_time.set_time(hours, minutes, seconds, time_format):
            return new_time

        print("Los valores de la hora no son válidos")
        return None

    @staticmethod
    def is_valid_format(time_format: str) -> bool:
        """Indica si el formato recibido está permitido."""
        return time_format.upper() in Time.TIME_FORMATS

    @classmethod
    def get_time_count(cls) -> int:
        """Devuelve el número de objeros Time creados."""
        return cls.time_count

    @property
    def hours(self) -> int:
        """Permite consultar las horas del objeto."""
        return self.__hours

    @property
    def minutes(self) -> int:
        """Permite consultar los minutos edl objeto"""
        return self.__minutes

    @property
    def seconds(self) -> int:
        """Permite consultar los segundos del objeto"""
        return self.__seconds

    @property
    def time_format(self) -> str:
        """Permite consultar el formato del objeto"""
        return self.__time_format

def show_time(time: Time) -> None:
    """Muestra la hora del objero con dos dígitos por campo."""
    print(f"{time.hours:02d}:{time.minutes:02d}:{time.seconds:02d} {time.time_format}")

def main() -> None:
    """Gestiona el menú de horas."""
    current_time = Time()

    while True:
        print("\n1. Introducir una nueva hora")
        print("2. Visualizar hora")
        print("3. Crear una hora a partir de una cadena")
        print("4. Terminar")

        option = input("Selecciona una opcion: ").strip()

        if option == "1":
            try:
                hours = int(input("Horas: "))
                minutes = int(input("Minutos: "))
                seconds = int(input("Segundos: "))
            except ValueError:
                print("Error: introduzca número enteros")
                continue

            time_format = input("Formato (AM, PM, 24 HOURS): ").strip()

            if current_time.set_time(hours, minutes, seconds, time_format):
                print("Hora actualizado correctamente.")
            else:
                print("Hora no válida. Se conserva la anterior")
        elif option == "2":
            show_time(current_time)
        elif option == "3":
            text = input("Introduzca la hora (HH:MM:SS FORMATO): ").strip()

            new_time = Time.from_string(text)

            if new_time is not None:
                current_time = new_time
                print("Hora creada correctamente")
        elif option == "4":
            break
        else:
            print("\n\nOpcion no válida")


if __name__ == "__main__":
    main()
