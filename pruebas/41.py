class Grupo:
    def __init__ (self):
        self.miembros = []
    def agregar (self, nombre):
        self.miembros.append(nombre)

a = Grupo()
b = Grupo()

a.agregar("pepa")
b.agregar("pig")

print(a.miembros)
