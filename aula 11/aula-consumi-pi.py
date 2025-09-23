#Pegar as informações de uma api
# Instalar a biblioteca - no terminal escreve: pip install requests
import requests

# def pegar_cotacoes():
#     cotacoes = requests.get("https://economia.awesomeapi.com.br/json/all&quot;)
#     if cotacoes.status_code == 200:
#         return cotacoes.json()
#     else:
#         print(cotacoes.status_code)
#         return None
   
# dados = pegar_cotacoes()
# print(dados["USD"]["name"])
# print(f"Valor do dolar: {dados["USD"]["bid"]}")
# print()
# print(dados["EUR"]["name"])
# print(f"Valor do Euro: {dados["EUR"]["bid"]}")
# print()
# print(dados["BTC"]["name"])
# print(f"Valor do bitcoin: {float(dados["BTC"]["bid"]):,.0f}")
cotacoes_15d = requests.get("https://economia.awesomeapi.com.br/json/daily/USD-BRL/30")
cotacoes_dic = cotacoes_15d.json()
print(cotacoes_dic)

for i, item in enumerate (cotacoes_dic):
    print(f"Dia {i+1}={item["bid"]}")
