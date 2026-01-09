def main():
    vezes = get_number()
    miar(vezes)

def get_number():
    while True:
        n = int(input("Quantas vezes?"))
        if n > 0:
            break
    return n

def miar(x):
    for _ in range(x):
        print("Miau")

main()