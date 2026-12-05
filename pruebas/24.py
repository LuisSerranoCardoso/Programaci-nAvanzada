counts = {}

text = input("Texto a contar: ")

for letter in text:
    counts[letter] = counts.get(letter, 0) + 1
print(counts)
