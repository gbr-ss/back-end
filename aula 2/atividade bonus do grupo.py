import random

numero_secreto3 = random.randint(1,11)
tentativa3 = 0
while tentativa3 != numero_secreto3:
    tentativa3 = int(input("Adivinha o número secreto entre 0 a 10:\n"))
    tentativa3 += 1
    if tentativa3 == numero_secreto3:
        print(f"Parabéns,Você acertou! com {tentativa3} tentativas.")
        break