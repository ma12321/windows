with open("estudantes.csv", "r") as file:
    for line in file:
        row = line.rstrip().split(",")
        #rstrip tira os \n que tinha
        #split separa no ponto selecionado, no caso na virgula
        print(f"Olá {row[0]}, bem vindo à {row[1]}!")


