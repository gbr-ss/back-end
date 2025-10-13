import requests

nome = input("Digite o seu nome para a saudação:\n")

response = requests.get(f"http://127.0.0.1:8000/saudacao/{nome}")

dados = response.json()
print(dados['mensagem'])