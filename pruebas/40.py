class Cuenta:
    creadas = 0
    def __init__ (self):
        Cuenta.creadas += 1
        self.saldo = 0

a, b = Cuenta(), Cuenta()

a.saldo = 8

print(Cuenta.creadas, a.saldo, b.saldo)
