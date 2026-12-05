text = "  Python es AMAZING   "

clean = text.lower().strip()
print(clean)

words = clean.split()
print(words)

for word in words:
    print(word, len(word))

print("-".join(words))
