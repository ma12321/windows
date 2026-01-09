def main():
    x = int(input("Digite o primeiro numero: "))
    print("O quadrado de primeiro é ", quadrado(x))
    """"Nesse caso tem que ser , e nao + pq buga e fala que ta tentando usar string na linha 3
    o errado = print("O quadrado de primeiro é " + quadrado(x))
    """

def quadrado(numero):
    return numero * numero

main()