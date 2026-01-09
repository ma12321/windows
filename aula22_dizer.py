import sys
import cowsay

#cowsay instalado com o pip3
if len (sys.argv) == 2:
    print("Oi", sys.argv[1])
else:
    x = input("Qual seu nome? ")
    if x == "Matheus":
        cowsay.trex("Oi " + x + "!")
    else:
        cowsay.cow("Oi " + x + "!")
    