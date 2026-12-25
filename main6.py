input_file = "input4.txt"

with open(input_file, "r", encoding="utf-8") as f:
    words = f.read().split()

counts = {}
result = []

for word in words:
    result.append(counts.get(word, 0))
    counts[word] = counts.get(word, 0) + 1

print(*result)
