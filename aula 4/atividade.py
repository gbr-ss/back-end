def conversor_REAL(valor):
    return valor * 5.39
def conversor_dolar(valor):
    return valor / 5.39
while True:
    valor = int(input("Digite o valor a ser convertido:\n"))
    conversao = input("Converter para (dolar) ou (real)?:\n").lower
    if conversao == "dolar":
        print(f"O valor da converção foi R${conversor_REAL(valor):,.2f}")
    elif conversao == "real":
        print(f"O valor da converção foi US${conversor_dolar(valor):,.2f}")
    else:
        print("erro")