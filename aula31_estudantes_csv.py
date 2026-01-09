import csv

name = input("Qual seu nome? ")
casa = input("Qual sua casa? ")

# w (write), ou seja escreve por cima do que tiver ali
# a (appending), ou seja, adiciona ao que tiver ali
# r (read), ou seja, le o que estiver ali
with open("estudantes.csv", "a") as file:
    writer = csv.writer(file)
    writer.writerow([name, casa])
    #metodo diferente para n ter q lembrar do close

