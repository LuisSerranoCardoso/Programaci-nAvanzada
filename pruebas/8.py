text = input("Escribe tu nota: ")

nota = int(text)

if nota >= 9:
    print("Sobresaliente")
elif nota >= 5:
    print("Sufuciente")
else:
    print("Suspenso")

print("Fin")
