import numpy as np
from utils import leer_float, leer_int, crear_menu

class MatrizFloat:
    """Representa una matriz de números decimales"""

    TIPO_DATO = np.float32

    def __init__(self) -> None:
        """Inicializa el objeto sin una matriz creada."""
        self._matriz = None
        self._nfil = 0
        self._ncol = 0

    @classmethod
    def matriz_identidad(cls, n: int) -> "MatrizFloat":
        """Crea y devuelve una matriz identidad de tamaño n por n"""
        nueva = cls()
        nueva._matriz = np.eye(n, dtype=cls.TIPO_DATO)
        nueva._nfil = n
        nueva._ncol = n
        return nueva

    @staticmethod
    def mismas_dimensiones(m1: "MatrizFloat", m2: "MatrizFloat") -> bool:
        """Indica si ambas matrices están creadas y tienen el mismo tamaño"""
        if m1._matriz is None or m2._matriz is None:
            return False

        return m1._nfil == m2._nfil and m1._ncol == m2._ncol

    def crear_matriz2D(self, nFil: int, nCol: int) -> None:
        """Crea una matriz de cerops con las dimensiones indicadas."""
        self._matriz = np.zeros((nFil, nCol), dtype=self.TIPO_DATO)
        self._nfil = nFil
        self._ncol = nCol

    def crear_matriz1D(self, nElementos: int) -> None:
        """Crear una matris de ceros de una fila y nElementos columnas."""
        self.crear_matriz2D(1, nElementos)

    def existe(self) -> bool:
        """Indica si la matriz está creada y contiene elementos."""
        return self._matriz is not None and self._matriz.size > 0

    def introducir(self) -> None:
        """Solicita un número decimanl para casa posición de la matriz"""
        if not self.existe():
            print("Error: primero debe crear una matriz no vacía.")
            return

        for i in range(self._nfil):
            for j in range(self._ncol):
                self._matriz[i, j] = leer_float(f"Valor para [{i}, {j}]: ")

    def mostrar(self) -> None:
        """Muestra las dimensiones y los elementos de la matriz."""
        if not self.existe():
            print("No hay una matriz creada con elementos")
            return

        print(f"Matriz de {self._nfil} filas y {self._ncol} columnas:")
        print(self._matriz)

    def sumar_matrices(self, otra_matriz: "MatrizFloat") -> "MatrizFloat":
        """Devuelve una nueva matriz con la suma de ambas."""
        if not MatrizFloat.mismas_dimensiones(self, otra_matriz):
            raise ValueError("Las matrices deben existir y tener las mismas dimensiones.")

        resultado = MatrizFloat()
        resultado._matriz = self._matriz + otra_matriz._matriz
        resultado._nfil = self._nfil
        resultado._ncol = self._ncol

        return resultado

    def restar_matrices(self, otra_matriz: "MatrizFloat") -> "MatrizFloat":
        """Devuelve una nueva matriz con la resta de ambas"""
        if not MatrizFloat.mismas_dimensiones(self, otra_matriz):
            raise ValueError("Las matrices deben existir y tener las mismas dimensiones.")

        resultado = MatrizFloat()
        resultado._matriz = self._matriz - otra_matriz._matriz
        resultado._nfil = self._nfil
        resultado._ncol = self._ncol

        return resultado

def main() -> None:
    """Ejecuta el menú principal de operaciones con matrices."""
    matriz = MatrizFloat()

    opciones = [
        "Construir matriz 1D",
        "Construir matriz 2D",
        "Construir matriz identidad",
        "Introducir matriz",
        "Mostrar matriz",
        "Operaciones con matrices", 
        "Terminar",
    ]

    while True:
        opcion = crear_menu(opciones)

        if opcion == 1:
            n_elementos = leer_int("Número de elementos: ")

            if n_elementos <= 0:
                print("El número de elementos debe ser mayor que cero.")
                continue

            matriz.crear_matriz1D(n_elementos)
            print("Matriz 1D creada.")

        elif opcion == 2:
            n_filas = leer_int("Número de filas: ")
            n_columnas = leer_int("Número de columnas: ")

            if n_filas <= 0 or n_columnas <= 0:
                print("El número de filas y columnas debe ser mayor que cero.")
                continue

            matriz.crear_matriz2D(n_filas, n_columnas)
            print("Matriz 2D creada.")

        elif opcion == 3:
            n = leer_int("Tamaño de la matriz identidad: ")

            if n <= 0:
                print("El tamaño debe ser mayor que cero.")
                continue

            matriz = MatrizFloat.matriz_identidad(n)
            print("Matriz identidad creada.")

        elif opcion == 4:
            matriz.introducir()

        elif opcion == 5:
            matriz.mostrar()

        elif opcion == 6:
            opciones_operaciones = [
                "Sumar matrices",
                "Restar matrices",
                "Volver al menú principal",
            ]

            while True:
                operacion = crear_menu(opciones_operaciones)

                if operacion == 3:
                    break

                if not matriz.existe():
                    print("Primero debe crear la matriz principal.")
                    continue

                n_filas = leer_int("Filas de la segunda matriz: ")
                n_columnas = leer_int("Columnas de la segunda matriz: ")

                if n_filas <= 0 or n_columnas <= 0:
                    print("Las dimensiones deben de ser mayores que cero.")
                    continue

                otra = MatrizFloat()
                otra.crear_matriz2D(n_filas, n_columnas)
                otra.introducir()

                try:
                    if operacion == 1:
                        resultado = matriz.sumar_matrices(otra)
                    else:
                        resultado = matriz.restar_matrices(otra)

                except ValueError as error:
                    print(error)
                    continue

                resultado.mostrar()

        elif opcion == 7:
            break

if __name__ == "__main__":
    main()
