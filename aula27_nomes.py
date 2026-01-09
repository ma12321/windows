names = []

for _ in range(3):
    names.append(input("Qual seu nome? "))
    
for name in sorted(names):
    print(f"Olá, {name}!")