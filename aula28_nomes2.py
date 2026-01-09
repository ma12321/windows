name = input("Qual seu nome? ")

# w (write), ou seja escreve por cima do que tiver ali
# a (appending), ou seja, adiciona ao que tiver ali
# r (read), ou seja, le o que estiver ali0
#nunca esquecer de dar close
file = open("names.txt", "a")
file.write(f"{name} \n")
file.close
