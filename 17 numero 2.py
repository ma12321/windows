while True:
    try:
        x = int(input("Qual o valor de x? "))
    
    except ValueError:
        print("X não é uma Int")
        
    else:
        #else é para caso não entre no except, ou seja, só se o try der certo
        break
        #break quebra o loop

print(f"X é {x}")

"""Metodo sem o else
while True:
    try:
        x = int(input("Qual o valor de x? "))
        break
    except ValueError:
        print("X não é uma Int")
print(f"X é {x}")

"""