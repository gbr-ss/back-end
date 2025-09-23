estoque = {
    100: {
        "descricao": "Placa de video GTX 1660 ti",
        "valor": 950.00,
        "marca": "Gygabyte confia"
    },
    200: {
        "descricao": "Fone Wireless",
        "valor": 50.00,
        "marca": "Sonya"
    },
}
def menu():
    print("\nMenu Estoque")
    print("1 - Listar produtos")
    print("2 - Adicionar produto")
    print("3 - Atualizar produto")
    print("4 - Remover produto")
    print("5 - Sair")
def operação1():
    for codigo, dados in estoque.items():
        print(f"\nCódigo: {codigo}")
        print(f"Descrição: {dados['descricao']}")
        print(f"Valor: R$ {dados['valor']}")
        print(f"Marca: {dados['marca']}")
        print("*" * 30)
def operação2():
    codigo = int(input("Digite o código do produto: "))
    if codigo in estoque:
        print("Código já cadastrado!")
    else:
        descricao = input("Descrição: ")
        Valor = float(input("Valor: "))
        marca = input("Marca: ")
        estoque[codigo] = {"descricao": descricao, "valor":Valor, "marca":marca}
        print("Produto adicionado com sucesso!")
def operação3():
    codigo = int(input("Digite o código do produto para atualizar: "))
    if codigo in estoque:
        descricao = input("Nova descrição: ")
        valor = float(input("Novo valor: "))
        marca = input("Nova marca: ")
        estoque[codigo] = {"descricao": descricao, "valor": valor, "marca": marca}
        print("Produto atualizado com sucesso!")
    else:
        print("Produto não encontrado!")
def operação4():
    codigo = int(input("Digite o código do produto para remover: "))
    if codigo in estoque:
        del estoque[codigo]
        print("Produto mão encontrado!")
    else:
        print("Produto não encontrado!")
def operação5():
    print*("Saindo do sistema...")
while True:
    menu()
    opcao = int(input("Escolha uma opção: "))
    if opcao == 1:
        operação1()
    elif opcao == 2:
        operação2()
    elif opcao == 3:
        operação3()
    elif opcao == 4:
        operação4()
    elif opcao == 5:
        operação5()
        break
    else:
        print("Opção invalida!")