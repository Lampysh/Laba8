def add_line(filename, text):
    with open(filename, "a", encoding="utf-8") as f:
        f.write(text + "\n")

    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()

    print(content, end="")


input_file = input("Enter the filename: ")
text = input("Enter the text to add: ")

add_line(input_file, text)
