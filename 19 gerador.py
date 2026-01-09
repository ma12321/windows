import random
"""Também dá para importar só um comando da library
exemplo:
from random import choice
    
"""

#https://docs.python.org/3/library/random.html

moeda = random.choice(["cara", "coroa"])
print (moeda)

numero = random.randint(1, 10)
print(numero)

cartas = ["J", "Q", "K"]
#embaralhar lista
random.shuffle(cartas)
print(cartas)
for carta in cartas:
    print(carta)