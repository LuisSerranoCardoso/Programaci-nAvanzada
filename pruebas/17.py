numbers = [3, 4, 7, 8]
evens = []

for number in numbers:
    if number % 2 == 0:
        evens.append(number)
print(evens)
evens[-1] = 40
print(evens)
