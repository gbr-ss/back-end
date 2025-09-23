import fucoes
valor = float(input("Digite um valor? "))
frete = float(input("Digite O frete? "))
total = fucoes.calcular_total(valor, frete)
print(f"O seu valor foi de {fucoes.formatar_moeda(total)}")
