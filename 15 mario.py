def main():
    imprimir_coluna(3)
    imprimir_linha(3)
    print()
    imprimir_quadrado(5)



def imprimir_coluna(altura):
    for _ in range(altura):
        print("#")

def imprimir_linha(largura):
    print("#" * largura)

"""imprimir quadrado v1
def imprimir_quadrado(lados):
    for _ in range(lados):
        for x in range(lados):
            print("#", end = "")
        print()
"""

def imprimir_quadrado(lados):
    for _ in range(lados):
        print("#" * lados)

main()