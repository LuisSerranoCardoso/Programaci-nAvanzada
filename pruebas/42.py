class Ticket:
    emitidos = 0
    def __init__ (self):
        Ticket.emitidos += 1
        self.numero = Ticket.emitidos

a, b = Ticket(), Ticket()
print(a.numero, b.numero, Ticket.emitidos)
