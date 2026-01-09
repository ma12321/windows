"""tipo decrescente
vezes = 3
while vezes != 0:
    print("Miau!")
    vezes = vezes - 1
"""


vezes = 3
contador = 0
while contador < vezes:
    print("Miau!")
    contador = contador + 1
    
for i in [0, 1, 2]:
    print("Miaau")

#é normal nomear _ quando for uma variavel que voce nao se importa com o valor para o programa, mas sim para o loop

for _ in range(vezes):
    print("au")

#o end="" é só para tirar o espaço vazio da ultima linha
print("Alooooo\n" * 3, end="")