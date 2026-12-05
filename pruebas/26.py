a = [1, 2, 3]
b = a
c = a[:]

b[0] = 9

print(a, c)
print(a is b, a is c, a == c)

b = [7]

print(a, b)
