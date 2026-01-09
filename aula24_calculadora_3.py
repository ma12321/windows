def main():
    x = int(input("Digite o numero: "))
    print("O quadrado de", x, "é", quadrado(x))


def quadrado(numero):
    return numero * numero

if __name__ == "__main__":
    main()