# r (read), ou seja, le o que estiver ali
with open("names.txt", "r") as file:
    lines = file.readlines()

for line in lines:
    print(f"Olá {line.rstrip()}!")
    #rstrip tira os \n que tinha
    
# METODO 2
print("\nMETODO 2 \n")

with open("names.txt", "r") as file2:
    for line2 in file2:
        print(f"Olá {line2.rstrip()}!")
        #rstrip tira os \n que tinha
        
# METODO 3
print("\nMETODO 3 \n")

with open("names.txt", "r") as file3:
    for line3 in sorted(file3):
        print(f"Olá {line3.rstrip()}!")
        #rstrip tira os \n que tinha