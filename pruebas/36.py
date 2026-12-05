class Punto:
    def __init__ (self, x, y):
        self.x = x
        self.y = y

p = Punto(1, 2)
q = Punto(3, 4)

p.x = 9

print(p.x, p.y)
