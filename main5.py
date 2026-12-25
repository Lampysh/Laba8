input_file = "input3.txt"
output_file = "output3.txt"

with open(input_file, "r", encoding="utf-8") as f:
    lines = f.readlines()

with open(output_file, "w", encoding="utf-8") as f:
    for line in lines:
        data = line.split()

        surname = data[0]
        grades = list(map(int, data[2:]))

        average = sum(grades) / len(grades)

        if average > 6:
            f.write(surname + "\n")
            