import requests
import json

# 1. Acessando a API
url = "https://economia.awesomeapi.com.br/json/daily/USD-BRL/30"
resposta = requests.get(url)
cotacoes = resposta.json()

# 2. Salvando os dados brutos em um arquivo JSON
with open("cotacoes.json", "w", encoding="utf-8") as arquivo:   
    json.dump(cotacoes, arquivo, indent=4)

# 3. Extraindo apenas as cotações (bid) e datas
valores = []
for i, item in enumerate(cotacoes):
    bid = float(item["bid"])
    print(f"Dia: {i+1} - Cotação: R$ {bid:.2f}")
    valores.append(bid)

# 4. Análises
maior = max(valores)
menor = min(valores)
media = sum(valores) / len(valores)

print(f"\nMaior cotação: R$ {maior:.2f}")
print(f"Menor cotação: R$ {menor:.2f}")
print(f"Média das cotações: R$ {media:.2f}")