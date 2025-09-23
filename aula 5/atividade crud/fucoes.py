def aplicar_desconto(valor):
    return valor - 10
def formatar_moeda(valor):
    return f"R${valor:,.2f}".replace(",", ".")
def calcular_total(valor, frete):
    return valor + frete