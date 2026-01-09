name = input("Qual seu nome? ")

# w (write), ou seja escreve por cima do que tiver ali
# a (appending), ou seja, adiciona ao que tiver ali
# r (read), ou seja, le o que estiver ali
with open("names.txt", "a") as file:
    file.write(f"{name} \n")
    #metodo diferente para n ter q lembrar do close

