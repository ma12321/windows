""" modo 1
x = int(input("O que é x? "))

'''O símbolo % em Python é chamado de operador modulo.
Ele retorna o resto da divisão do operando da esquerda pelo operando da direita.
Ele é usado para obter o resto de um problema de divisão'''

if x % 2 == 0:
    print("Even")
else:
    print("Odd")"""

def main():
    x = int(input("O que é x? "))
    if is_even(x):
            print("Even")
    else:
           print("Odd")


"""def 1
def is_even(abc):
    if abc % 2 == 0:
        return True
    else:
        return False
"""
""" def 2
def is_even(abc):
    return True if abc % 2 == 0 else False
"""
#def 3 acaba retornando true pq da certo, já que a resposta é verdadeira
def is_even(abc):
    return abc % 2 == 0

main()