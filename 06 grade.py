x = int(input("Qual a pontuação do aluno? "))

"""modo1 com AND
if x > 100:
    print("Nota impossivel")
elif x >= 90 and x <= 100:
    print("Nota A")
elif x >= 80 and x < 90:
    print("Nota B")
elif x >= 70 and x < 80:
    print("Nota C")
elif x >= 60 and x < 70:
    print("Nota D")
else:
    print("Nota F")
"""

"""Modo 2
if x > 100:
    print("Nota impossivel")
elif 90 <= x <= 100:
    print("Nota A")
elif 80 <= x < 90:
    print("Nota B")
elif 70 <= x < 80:
    print("Nota C")
elif 60 <= x < 70:
    print("Nota D")
else:
    print("Nota F")
"""

if x > 100:
    print("Nota impossivel")
elif x >= 90:
    print("Nota A")
elif x >= 80:
    print("Nota B")
elif x >= 70:
    print("Nota C")
elif x >= 60:
    print("Nota D")
else:
    print("Nota F")