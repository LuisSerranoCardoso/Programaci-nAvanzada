notas = {"Ana" : 8, "Luis" : 6}

names = ["Ana", "Eva"]

for name in names:
    notas[name] = notas.get(name, 0) + 1

print(notas)
