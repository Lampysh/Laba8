import random

words = input("Enter a list of words separated by spaces: ").split()

random.shuffle(words)

print(*words)
