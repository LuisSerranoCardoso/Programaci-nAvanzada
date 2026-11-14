text = input("Año a comprobar si es bisiesto: ")

year = int(text)

print(year % 400 == 0 or year % 4 == 0 and year % 100 != 0)


