produtos = {
    "mouse": 100.00,
    "teclado": 150.00,
    "monitor": 829.99,
    "headset": 500,
    "gabrinete":100,
    
}



while True:
        item = input("Informe o produto para pesquisar o preço ou (0 para sair):\n").strip().lower()
        if item == "0":
            break
        if item in produtos:
         print(f"Produtos {item} custa R${produtos[item]}")
        else:
            pergunta = input(f"{item} não encontrado! Gostaria de adicionar o produto?\n").strip().lower()
        if pergunta == "s" or pergunta == "sim":
            item_cadastrado = input(f"Digite o nome do produto:\n")
            valor_do_produto = float(input(f"coloque  o valor do produto:\n"))
            produtos[item_cadastrado] = valor_do_produto
            print("item foi colocado na lista com sucesso")
            print(f"produtos[item_cadastrado]")
for chave, valor in produtos.items():
    if valor <= 1000:
        produtos[valor] = valor *1.10
    elif valor >=1000 and valor <= 2000:
        produtos[valor] = valor * 1.15
    elif valor >= 2000:
        produtos[valor] = valor * 1.20
