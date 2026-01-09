pergunta = "Qual o seu nome? \n"

#Deixar maiusculo a primeira letra da frase
pergunta = pergunta.capitalize()

x = input(pergunta).strip().title()

# comentario de uma linha usa hastag
"""
#remover espaços extras da string (str) com strip
#deixar todas as palavras com a primeira letra maisucula com title
x = x.strip().title()
"""

#dividir o x em primeiro e segundo nome
primeiro, segundo = x.split(" ")

print("hello word")
"""
comentario de varias linhas usa 3 pares de parenteses
https://docs.python.org/3/library/functions.html#print

https://docs.python.org/3/library/stdtypes.html#string-methods

print(*objects, sep=' ', end='\n', file=sys.stdout, flush=False)¶

"""
#print(x)
#print("Olá, " + x)
#print("oo", pergunta, x, sep= '\n - \n', end='!')
#print(f"Olá, {x}")
print(f"Olá, {segundo}")