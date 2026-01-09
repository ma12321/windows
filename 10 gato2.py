vezes = 3
contador = 0
while True:
    vezes = int(input("Quantas vezes?"))
    if vezes < 0:
        print("Não pode ser negativo")
        continue
    else:
        break

for _ in range(vezes):
    print("au")