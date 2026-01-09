try:
    x = int(input("Qual o valor de x? "))
    
except ValueError:
    print("X não é uma Int")
    
else:
    #else é para caso não entre no except, ou seja, só se o try der certo
    print(f"X é {x}")