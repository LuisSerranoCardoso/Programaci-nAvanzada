counts = {}

for name in ["Ana", "Luis", "Ana", "Luis", "Ana"]:
    counts[name] = counts.get(name, 0) + 2
for name, count in counts.items():
    print(name, count)
