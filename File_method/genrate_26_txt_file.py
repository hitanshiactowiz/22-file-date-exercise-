# Write a Python program to generate 26 text files named A.txt, B.txt, and so on up to Z.txt.

import os

main_folder = os.mkdir("D:/Python Program/22nd_Dec/File_method/Gen_26_file")

for i in range(65,91):
    file_name = f"{chr(i)}.txt"
    file_path = f"D:/Python Program/22nd_Dec/File_method/Gen_26_file/{file_name}"
    # file_path = os.path.join(main_folder,file_name)

    file_create = open(file_path,"x")
    file_create.close()
