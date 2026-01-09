import sys

#https://docs.python.org/3/library/sys.html

print("Oi", sys.argv[1])

#colar no terminal /usr/local/bin/python3 "/Users/matheusbub/Documents/VSCode/Aula 1/21 nome.py" 
# e um nome depois das aspas ou um nome com aspas exemplo: Joao ou "joao perreira"

#sys.exit encerra o programa
# sys.exit("Programa encerrado")

if len(sys.argv) < 2:
    sys.exit("Too few arguments")

for arg in sys.argv[1:]:
    print ("hello, my name is", arg)