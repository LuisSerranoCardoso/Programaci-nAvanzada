a = [4, 5, 6, 7]

print(a[1:3])
print(a[-1])
print(a[99:])
print(a[2:0:-1])

parimpar = ([],[])

par, impar = parimpar

for n in a:
    if n % 2 == 0:
        par.append(n)
    else:
        impar.append(n)

print(parimpar)
