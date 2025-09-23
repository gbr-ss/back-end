#Imprimir usando o print()
#print("Aula 01 python")

#Tipos de dados
#variavel
#num_1 = 10
#num_2 = 20
#Operção de soma
#total_soma = num_1 + num_2
#Exibir o resultado
#print(total_soma)

#Tipos de dados (int, floa, bool, str)
#str - texto
#dados1 = "Olá, mundo!"
#print(type(dados1) )
#int
#dados2 = 10
#print(type(dados2))
#float
#dados3 = 10.5
#print(type(dados3))
#bool
#dados4 = False
#print(type(dados4))

#Interagir com o usuario
#input()
#numero_1 = input("Digite o primeiro número:")
#numero_2 = input("Digite o segundo número:")
#total_soma = num_1 + numero_2
#print(total_soma)
#Exibir texto com variavel 
#print("O resultado da soma é", total_soma)
#print(f"o resultado da some é {total_soma}")
#Chamando multiplas variaveis dentro do print
#print(f"A soma do {numero_1} e {numero_2}")

#Manipulação de strings
#Concatenar
#nome = "Gabriel"
#sobrenome = "Santos"
#Juntar a strings
#nome_completo = nome + " " + sobrenome
#print(nome_completo)

#Fatiamento de strings
#texto = "super-man"
#print(texto[0])
#print(texto[0:2])
#print(texto[2:6])
#print(texto[6:])
#Transformação de strings
#print(texto.upper()) #maiuscula
#print(texto.lower()) #minusculo
#print(texto.capitalize())
#print(texto.strip()) #remover os espaços em branco do inicio e do fim
#print(texto.split(*-*))
#Contagem de caracteres
#print(len(texto))
#if True:
#    print("Dentro do bloco")
#print("Fora do bloco")
#
#if 10 < 50:
#    print("é Verdadeiro")
#else:
#    print("É falso")
     
#porta = int(input("Escolha uma porta (1, 2 ou 3 ): "))
#if porta == 1:
#    print("Você encontrou um dragão!")
#elif porta == 2:
#    print("Você achou um baú de tesouro!")
#elif porta == 3:
#    print("Você entoru numa sala secreta cheia de livros mágicos")
#else:
#    print("porta inexistente. Você bateu a cara na o parede!")

#operador and (e)
salario = 2500
if salario >= 2000 and  salario <= 5000:
    print("Sálario dentro da faixa permitida")
else:
    print("Sálario fora da faixa permitada")

#Opearador or (ou)
dia = input("Digite o dia da semana: ")
if dia == "sabado" or dia == "domingo":
    print("É final de semana!")
else:
    print("É um dia útil")

#Operador not (não)
nome = input("Digite seu nome: ")
if not nome:
    print("Nome não pode ser vazio!")
else:
    print(f"Bem-vindo, {nome}")