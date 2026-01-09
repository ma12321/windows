def main():
    x = pegar_int()
    print(f"X é {x}")

def pegar_int():
    while True:
        try:
            n = int(input("Qual o valor de x? "))
        
        except ValueError:
            print("X não é uma Int")
            #existe o comando pass para botar dentro do except para ele voltar ao try sem exibir nenhum erro e comecar dnv
            
        else:
            return n
            #return já quebra o loop, dai n precisa do break



"""Metodo sem o else e com return simplificado na linha do input
def pegar_int():
    while True:
        try:
            return int(input("Qual o valor de x? "))
        
        except ValueError:
            print("X não é uma Int")


"""

main()