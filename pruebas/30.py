def pares(end):
    result = []
    for n in range(1, end + 1):
        if n % 2 == 0:
            result.append(n)
    return result

total = pares(20)
print(total)
