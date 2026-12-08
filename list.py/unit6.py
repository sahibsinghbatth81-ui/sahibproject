file = input("Enter file name: ")
fin = open(file, "r")
fout = open("unit63.txt", "w")

for i in fin:
    fout.write(i)

fin.close()
fout.close()

fin = open("unit63.txt", "r")
for i in fin:
    print(i, end="")
fin.close()
