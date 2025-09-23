# #Isso é uma lista
# estudantes_list = ["Caua", 43,"Iza", 57, "Iago", 13]
# print(estudantes_list)
# print( type(estudantes_list))

# #Isso é uma tupla
# estudates_tupla = ("Emilly", 29, "Gabriel", 72, "Balder", 35)
# print(estudates_tupla)
# print(type(estudates_tupla))

# #Conjunto (set
# # Não aceita itens duplicados.
# numeros = {1,2,3,4,4,2}
# print(numeros)
# print(type(numeros))

# #isso é um dicionario
# estudantes = {
#     "Murilo": 26,
#     "Joana": 95,
#     "Francisco": 52 
# }
# print(estudantes)
# print(type(estudantes))

# #Usando o dict() para criar o dicionario
# produto = dict(nome="Caderno", preco=20.50)
# print(produto)

# aluno = {
#      "nome": "Gabriel",
#      "idade": 33,
#      "Curso": "Back-end"    
# }

# print(aluno["nome"])

# Usando gent() para evitar erro
# print(aluno.get('name', 'Não existe essa chave'))

#print(f"Oaluno {aluno['nome']} faz o curso de {aluno['curso']} e tem {aluno['idade']} anos")

# #Alterando o valor do dicionaro
# aluno["idade"] = 18
# print(aluno)

# #Adicionar um valor no dicionario (chave e valor)
# aluno["nota"] = 9.5
# print(aluno)

# #remover o valor
# del aluno["idade"]
# print(aluno)

#remover e retornar o valor
# valor_removido = aluno.pop("curso")
# print(f"O valor removido é :{valor_removido}")
# print(aluno)

#Juntando dois dicionários
# pessoa = {
#     "nome": "Fulano",
#     "sobrenome": "de tal"
# }
# local = {
#     "UF": "SP",
#     "Cidade": "São Paulo"
# }
# #copiando um dicionario
# backup = pessoa.copy()
# pessoa.update(local)
# print(pessoa)
# print(backup)

# #obetendo itens, chaves e valores
# carro = {
#     "marca": "Honda",
#     "modelo": "HRV",
#     "ano_modelo": 2018
# }
# print(f"Itens do dicionários carro: {carro.items()}")
# for chave, valor in carro.items():
#     print(f"- {chave} = {valor}")

# print(f"Chaves do dicionario de carro: {carro.keys()}")
# print(f"Valores do dicionario de carro: {carro.keys()}")

#Exemplo - Cadastro de alunos
# aluno = {
#     "nome": "Eduardo",
#     "idade": 28,
#     "notas": [7.5, 8.5, 6.5]
# }

# media = sum(aluno["notas"]) / len(aluno["notas"])
# print(f"O aluno {aluno['nome']} tem média {media:.2f}")
# print(f"O aluno {aluno['nome']} tem média {round(media)}")
# aluno["media"] = round(media)
# print(aluno)


#Dicionarios aninhados
# Um dicionario dentro de outro dicionário
# alunos = {
#     100: {
#         "nome": "Emilly",
#         "idade":23,
#         "notas": [7.5,8.5,9.3]        
#     },
#     200: {
#         "nome": "Igor",
#         "idade": 30,
#         "notas":[6.5, 8.5, 10]

#     }
# }

# print(alunos[100]["nome"])

# print(sum(alunos[100]["notas"]))
# alunos[100]["notas"].append(10)
# print(alunos[100])

# alunos[300] = { "nome": "Guilherme", "idade": 20, "notas": [10, 5.5, 6.5, 8.0]}

# print(alunos[300])


#Estoque de produtos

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
        print(f"Produto {item} não encontrado!")
     