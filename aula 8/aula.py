# Operador condicional ternário
# variavel = resultado_se_verdadeiro if condicao else resultado_se_falso
# idade = 17
# maioridade = "Maior de idade" if idade >= 18 else "Menor de idade"
# print(maioridade)


# numero = int(input("Digite um número: "))
# status = "Par" if numero % 2 == 0 else "Impar"
# print(status)



#List comprehension
# [expressão for item in iterável]
# [expressão for item in iterável if condição]

#Jeito tradicional
# numeros = []
# for i in range(5):
#     numeros.append(i * 2)
# print(numeros)

# # Com list comprehension
# numeros = [ i * 2 for i in range(5) ]
# print(numeros)


# # Criar uma lista com os números pares de 0 a 10.
# pares = []
# for numero in range(11):
#     if numero % 2 == 0:
#         pares.append(numero)
# print(pares)  # [0, 2, 4, 6, 8, 10]

# # Colocando o append junto do for
# pares = []
# for numero in range(11): pares.append(numero)  # sem if ainda
# print(pares)

# #Passando o append para dentro da sintaxe de list comprehension
# pares = [numero for numero in range(11)]
# print(pares)

# # Adicionando a condição if
# pares = [numero for numero in range(11) if numero % 2 == 0]
# print(pares)


#Exercicio
"""
Desafio – Missão: Refatorar para List Comprehension
Você recebeu um código de um programador antigo que não conhecia list comprehension.
Sua missão é refatorar todo o código usando list comprehension, sem alterar o resultado final.
"""
# 1 - Lista com os quadrados de 1 a 10
# quadrados = []
# for n in range(1, 11):
#     quadrados.append(n**2)

# # 2 - Filtrar apenas os nomes com mais de 5 letras
# nomes = ["João", "Fernanda", "Pedro", "Gabriela", "Ana"]
# nomes_longos = []
# for nome in nomes:
#     if len(nome) > 5:
#         nomes_longos.append(nome)

# # 3 - Criar lista com números de 1 a 20 que sejam múltiplos de 4
# multiplos_4 = []
# for n in range(1, 21):
#     if n % 4 == 0:
#         multiplos_4.append(n)

# # 4  - Criar lista com as palavras em maiúsculo que não começam com "A"
# palavras = ["python", "java", "angular", "csharp", "assembly"]
# resultado = []
# for p in palavras:
#     if not p.startswith("a"):
#         resultado.append(p.upper())

# print(quadrados)
# print(nomes_longos)
# print(multiplos_4)
# print(resultado)


#Funçoes lambda
# Variável = lambda parâmetro: expressão

def pontencia(numero):
    resultado = numero ** 2 
    return resultado 
print(pontencia(8))

# Definindo uma expressão lambda
pontencia_lambda = lambda numero: numero ** 2
print(pontencia_lambda(5))


soma_lambda = lambda num1, num2: num1 + num2
print(soma_lambda(10,5))