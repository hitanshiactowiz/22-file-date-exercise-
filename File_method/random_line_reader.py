# Write a Python program to read a random line from a file. 

import random

file_path = f"D:/Python Program/22nd_Dec/document.txt"

uniq_word = []

with open(file_path,"r") as file:
    for word in file:
        uniq_word.append(word) 

random_line = random.choice(uniq_word)
print(random_line)
