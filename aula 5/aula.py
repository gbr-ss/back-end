
# Nomeando parâmetros
# como passar os argumentos fora de ordem e mesmo assim funcionar

# def  retangulo(largura,altura, caracter="*"):
#     linha = largura * caracter
#     for _ in range(altura):
#         print(linha)

# # retangulo(3,3,"⬜")
# #notas = [10,8,6,8,9,10]
# def calcular_media(*notas):
#     total_soma = 0
#     for valor in notas:
#         total_soma += valor
#     return f"{total_soma / len(notas):.1f}
# print(calcular_media(10,9,8,5,6,7,9))

# def cumprimento(*nomes):
#     for nome in nomes:
#         print(f"Olá, {nome}")
# cumprimento("Gabrie", "Davi", "Eduardo", "Emilly", "Igor")

#Funções como parâmetro

# def soma(n1,n2):
#     return n1 + n2
# def multi(n1,n2):
#     return n1 * n2

# def calcular(funcao,n1,n2):
#     return funcao(n1,n2)

# total_soma = calcular(soma,53,20)
# print(total_soma)

# Funçoes Recursivas
# def contagem_regressiva(numero):
#     if numero == 0:
#         print("Decolar")
#     else:
#         print(numero)
#         contagem_regressiva(numero - 1)
# contagem_regressiva(10)


import operacao as op

total_soma = op.soma(10,8,9,6)
print(total_soma)