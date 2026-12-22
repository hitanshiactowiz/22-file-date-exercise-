# Write a Python program to create a file where all letters of English 
# alphabet are listed by specified number of letters on each line 

main_folder_path = "D:/Python Program/22nd_Dec/File_method"

file_path = f"D:/Python Program/22nd_Dec/File_method/Alphabet.txt"

with open(file_path,"w") as file:
    for i in range(65,91):
        file.write(f"{chr(i)}\n")
        # print(f"{chr(i)}\n")
    file.close()