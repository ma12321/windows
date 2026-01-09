x = int(input("Digite o primeiro numero: "))
y = int(input("Digite o segundo numero: "))

""" Caso não teinha usado o int() na hora do input da para usar dps
z = int(x) + int(y)
"""

print(x + y)


#float https://docs.python.org/3/library/functions.html#round

a = float(input("Digite o terceiro numero: "))
b = float(input("Digite o terceiro numero: "))

z = round(999.9 + 1)
print(z)
print(f"{z:,}")

divisao = a / b
print(divisao)
divisao = round(divisao, 2)
print(f"{divisao:.2f}")