x = int(input("Digite o primeiro numero: "))
y = int(input("Digite o segundo numero: "))

"""
if x < y:
    print(x, "é menor que", y)
if x > y:
    print(x, "é maior que", y)
if x == y:
    print(x, "é igual", y)
"""

if x < y or x > y:
    print(x, "não é igual a", y)
else:
    print(x, "é igual a", y)

if x !=y:
    print(x, "não é igual a", y)
else:
    print(x, "é igual a", y)


if x < y:
    print(x, "é menor que", y)
elif x > y:
    print(x, "é maior que", y)
elif x == y:
    print(x, "é igual a", y)