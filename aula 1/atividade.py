resposta = 0
telefone = input("Telefonou para a vítima?").lower
local = input("Esteve no local do crime?").lower
perto = input("Mora perto da vítima?").lower
agiota = input("Devia para a vítima?").lower
trabalho = input("Já trabalhou com a vítima?").lower

if telefone == "s" or telefone == "sim":
    resposta += 1
elif local == "s"  or telefone =="sim":
    resposta += 1 
elif perto == "s"  or telefone == "sim":
    resposta += 1
elif agiota == "s" or telefone == "sim":
    resposta += 1
elif agiota == "s" or telefone == "sim":
    resposta += 1

if resposta == 2:
    print("Suspeito")
elif resposta == 3 or 4:
    print("Cúmplice")
elif resposta == 5:
    print("Assasino")