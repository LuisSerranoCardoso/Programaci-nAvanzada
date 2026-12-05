def dividir_segundos(total: int) -> int:
    minutes = total // 60
    remaining = total % 60
    return minutes, remaining

entrada = input("Segundos a convertir: ")
salida = int(entrada)

minutes, seconds = dividir_segundos(salida)
print(f"{minutes} min, {seconds} s")

