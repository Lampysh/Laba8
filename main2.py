input_file = "input.txt"

with open(input_file, "r", encoding="utf-8") as f:
    lines = f.readlines()

for line in lines:
    print(line, end="")
