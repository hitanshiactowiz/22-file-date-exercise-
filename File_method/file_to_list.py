# Write a Python program to read a file line by line and store it into a list.

file_path = f"D:/Python Program/22nd_Dec/document.txt"
with open(file_path,"r") as file:
    for lines in file:
        print(lines)

    file.close()