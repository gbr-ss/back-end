import random

numero_secreto = random.randint(1,101)
tentativa = 0
pergunta = 0
while pergunta != numero_secreto:
    pergunta = int(input("Adivinha o codigo secreto entre 0 a 100:\n"))
    tentativa += 1
    if pergunta < numero_secreto:
        print("Tente um número maior!")
    elif pergunta > numero_secreto:
        print("Tente um número menor!")
print(f"Parabéns,Você abriu a porta com {tentativa} tentativas")

numero = 0
numero_passos = int(input("Digite o número de passos desejados: "))
while True:
    for i  in range(numero_passos):
        numero += 1 
        print(f"Você deu {numero} passos!")
    break

numero_secreto2 = 0
tentativa2 = 0
while True:
    pergunta2 = int(input("Adivinha o codigo secreto : "))
    tentativa2 += 1
    if pergunta2 < numero_secreto2:
        print("ERRO!")
    elif pergunta2 > numero_secreto2:
        print("")
    elif pergunta2 == numero_secreto2:
        print(f"Parabéns,Você abriu a porta com {tentativa2} tentativas")
        break