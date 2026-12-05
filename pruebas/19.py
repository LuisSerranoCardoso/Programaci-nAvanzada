lista = [2, -1, 0, 5]
positivos = []

for n in lista:
    if n > 0:
        positivos.append(n)

print(positivos)

lista[0] = 90
print(lista)
