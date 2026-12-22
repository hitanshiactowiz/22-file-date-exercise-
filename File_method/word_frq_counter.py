# Write a Python program to count the frequency of words in a file.

from collections import Counter

file_path = f"D:/Python Program/22nd_Dec/document.txt"

uniq_word = []

with open(file_path,"r") as file:
    for line in file:
        words = line.lower().split()
        word_counts = Counter(words)
        print(word_counts)
