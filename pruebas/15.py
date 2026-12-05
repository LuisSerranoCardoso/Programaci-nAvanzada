text = "   Hola MUNDO   "

trans = text.upper().strip()
print(trans)

words = text.lower().strip().split()

for word in words:
    print(word, len(word))
    print("*"*len(word))
