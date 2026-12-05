class Cuenta:
    def __init__(self, saldo):
        self.saldo = saldo
    def ingresar(self, cantidad):
        self.saldo += cantidad
    def doble(self):
        return self.saldo * 2

a, b = Cuenta(10), Cuenta(20)

a.ingresar(5)

print(a.doble(), b.saldo)
