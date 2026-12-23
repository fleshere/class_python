i = input("입력 : ")

with open(r"./fileIO/ioFile.txt", 'w', encoding='utf-8') as f:
    f.write(f"{i}")

