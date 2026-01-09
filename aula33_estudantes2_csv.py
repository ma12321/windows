import csv

name = input("Qual seu nome? ")
house = input("Qual sua casa? ")

# w (write), ou seja escreve por cima do que tiver ali
# a (appending), ou seja, adiciona ao que tiver ali
# r (read), ou seja, le o que estiver ali
with open("estudantes.csv", "a") as file:
    writer = csv.DictWriter(file, fieldnames=["nome", "casa"])
    writer.writerow({"nome": name, "casa": house})
    #PODE MUDAR A ORDEM SEM PROBLEMAS DESSA FORMA
    #writer.writerow({"casa": house,"nome": name})
    #metodo diferente para n ter q lembrar do close

