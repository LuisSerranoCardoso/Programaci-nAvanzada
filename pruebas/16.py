text = input("Frase a tranformar: ")

words = text.lower().strip()
print(words)

contador = 0
palabra = text.split()

for word in palabra:
    contador += 1
print(contador)
