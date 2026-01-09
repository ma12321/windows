from re import match


nome = input("Qual seu nome? ")

"""
if nome == "Harry":
    print("Gryffindor")
elif nome == "Ron":
    print("Gryffindor")
else:
    print("sei la")
"""

match nome:
    case "Harry" | "Ron" | "Hermione":
        print("Gryffindor")
    case "Abacate":
        print("Fruta")
    case "Draco":
        print("Soncerina")
    case _:
        print("Sei la")
