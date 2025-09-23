# #Criando uma função 
# def nome_da_função():
#     print("olá,mundo")

# #Chamar a função
# nome_da_função()

# #Funções com parâmetros
# def saudacao(nome):
#     print(f"Olá< {nome}")

# # Argurmento, valor real passado ao chamar função
# saudacao("Gabriel")

#Retorno de valores (return)
# def soma(a,b,c):
#     resultado = a + b + c
#     return resultado

# print(soma(10,50,2))


# def verificar_par(numero):
#     if numero % 2 == 0:
#         return print("É par")
#     else:
#         return print("É impar")
    
# verificar_par(584)

#Exemplo - Tradutor de gírias
# def traduzir_giria(giria):
#     if giria.lower() == "pode pá":
#         return "Concodo / tudo bem"
#     elif giria.lower() == "diva":
#         return "Mandou bom"
#     elif giria.lower() == "foda":
#         return "algo muinto incrivel"
#     elif giria.lower() == "Fake":
#         return "Falço"
#     elif giria.lower() == "nem te conto":
#         return "Algo surpreendente"
#     elif giria.lower() == "desulmilde":
#         return "Arrogante"
#     elif giria.lower() == "gado":
#         return "faz tudo por mulher"
#     elif giria.lower() == "nice":
#         return "alg q aconteceu q é bom"
#     elif giria.lower() == "chapou":
#         return "viajou"
# print(traduzir_giria(input("Digite a gíria que deseja:\n")))
#Exemplo
# def soma(n1, n2):
#     return n1 + n2

# def  subtracao(n1,n2):
#     return n1 - n2

# def  divisão(n1,n2):
#     return n1 / n2

# def  vezes(n1,n2):
#     return n1 * n2

# print("*" * 30)
# print("Bem vindo a calculadora!")
# print("*" * 30)
# num1 = float(input("digite o primeiro numero da operação:\n"))
# num2 = float(input("digite o segundo numero da operação:\n"))
# opcao = input("Digite a operação desejada (+,-,x ou /):\n").strip().lower()

# if opcao == "+":
#     print(f"O valor da soma entre {num1} e {num2} é {soma(num1,num2)}")
# elif opcao == "-":
#     print(f"O valor da subtração entre {num1} e {num2} é {subtracao(num1,num2)}")
# elif opcao == "x":
#     print(f"O valor de vezes entre {num1} e {num2} é {vezes(num1,num2)}")
# elif opcao == "/":
#     if num2 == 0:
#         print("vai dar 0")
#     else:
#         print(f"O valor da divisão entre {num1} e {num2} é {divisão(num1,num2)}")

#Variáveis locais e globais
# valor = 100 #isso é uma variavel global
# def calcular():
#     global valor
#     valor = 50#Isso é uma variavel local
    

# print(valor)
# calcular()
# print(valor)

# def ola(nome="visitante"):
#     return f"olá, {nome}"
# print(ola())