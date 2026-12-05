class Cuenta:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

a = Cuenta("Ana", 10)
b = Cuenta("Luis", 2000)

print(a.titular, a.saldo)
print(b.titular, b.saldo)
