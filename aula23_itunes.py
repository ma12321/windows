import requests

#instalei requests com pip3 (pip3 install requests)

x = input("Digite o nome de uma banca: ")
resposta = requests.get("https://itunes.apple.com/search?entity=song&limit=10&term=" + x)
print(resposta.json())
print()

lista = resposta.json()
for resultado in lista["results"]:
    print(resultado["trackName"])