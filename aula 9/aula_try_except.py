# # # # # #Trabalhando com try e except

# # # # # #SytanxError - erro de escrita
# # # # # numero = 10
# # # # # texto = "Olá, mundo"

# # # # # if numero > 10
# # # # #     prit("Onúmero é maior que 10")


# # # # #IndentationError - Erro de indentação
# # # # def soma(n1,n2):
# # # #     return n1 + n2

# # # # total = soma(10,98)
# # # #  print(f"O resultado da soma é {total}")


# # # # for i in range(5):
# # # # print(i)


# # # #Key error - erro de chave inexistente
# # # estoque ={ "codigo": 1, "nome": "Davi", "telefone": "4002-8922"}
# # # print(estoque["Nome"])
# # # print(estoque["celular"])



# # # #NameError - quando a variavel não for declarada
# # # x = 10
# # # y = 30

# # # print(f"O resultado da some é {X + y}")

# # # def media(*notas): 
# # # sum(notas) / len(notas)

# # # resultado = media_total(10,7,8,9)


# # #ValueError - valor fora do intervalo certo
# # print(int(5.75))
# # print(int("38"))
# # # print(int("Quero café"))

# # inteiro = 5
# # lista = []
# # lista.remove(inteiro)


# #TypeError - tipo de dado incompatítivel
# print(250 + "Gabriel")

# inteiro = 52
# x = inteiro[1]


# # IndexError - tentativa de acessar um índice que não existe em
# # (lista, tupla, string ou dicionario)
# lista_comida = ["pizza", "strogonoff", "churrasco"]
# print(lista_comida[0])
# print(lista_comida[5])


# #ZeroDivisionError
# valor = int(input("Digite um número: "))
# soma = valor + 10
# resultado = soma / valor

# #Try e except
# #Tratando exceções
# try:
#     valor = int(input("Digite um número: "))
#     soma = valor + 10
#     resultado = soma / valor

# except ZeroDivisionError:
#     print("Não pode dovodor por zero!")
#   except ValueError:
#     print("Digite apenas números")
# else:
#     print("Não dei erro!")
# finally:
#   print("Esta linha será executada ocorrendo erro ou não")

#Procurar um produto no estoque
# estoque = {"canate": 25, "caderno": 15, "borracha": 5}
# def buscar_produto(produto):
#     try:
#         return f"Estoqie do {produto} é {estoque}"
#     except KeyError:
#         return f"Produto {produto} não encontrado no estoque."

# print(buscar_produto("caneta"))
# print(buscar_produto("Lapis")) 