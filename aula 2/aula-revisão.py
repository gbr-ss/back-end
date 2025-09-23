#Loop while
#Repete um bloco de  còdigos enquanto uma condição for verdade:
# contador = 0
# while contador < 5:
#     print(contador)
#     contador += 1

#Exemplo com contagem regressiva
# contagem = 10
# while contagem > 0:
#      print(contagem)
#      contagem -= 1
# print("Lançamento!em")

#Exemplo - jogo de adivinhação
# import random

# numero_secreto = random.randint(1,11)
# tentativa = 0
# while tentativa != numero_secreto:
#    tentativa = int(input("Adivinha o número secreto entre 0 a 10:\n"))
#    if tentativa < numero_secreto:
#        print("Tente um número maior!")
#    elif tentativa > numero_secreto:
#        print("Tente um número menor!")
#print("Parabéns,Você acertou!")