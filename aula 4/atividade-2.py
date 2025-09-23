def sobrenome(nome):
    sobrenome = input("Voce quer digitar seu sobrenome?(s/n) ").lower()
    if sobrenome == "s":
        sobrenome2 = input("Qual é seu sobrenome? ")
        print(f"Bem-vindo {nome} {sobrenome2}")
    else:
        print(f"Bem-vindo {nome}")
sobrenome(input("Digite o seu nome:  "))