def read_lines(filename, n):
    with open(filename, "r", encoding="utf-8") as f:
        lines = f.readlines()

    return lines[:n]


input_file = "input.txt"
n = 2

print(read_lines(input_file, n))
