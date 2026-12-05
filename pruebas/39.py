class Contador:
    def __init__ (self):
        self.valor = 0
    def avanzar(self):
        self.valor += 1

a = Contador()
b = Contador()

n = 0
c = 0

while n < 11:
    a.avanzar()
    n += 1

while c < 30:
    b.avanzar()
    c += 1

print(a.valor, b.valor)
