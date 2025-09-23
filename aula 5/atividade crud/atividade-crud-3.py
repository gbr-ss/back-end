import fucoes
while True:
    perg=int(input("-----Menu-----\n1-Desconto\n2-frete\n3-Para o sistema\n"))
    if perg == 1:
        valor = fucoes.aplicar_desconto(int(input("Digite o valor? ")))
        print(f"O seu desconto foi de {fucoes.formatar_moeda(valor)}")
    elif perg == 2:
        valor = float(input("Digite um valor? "))
        frete = float(input("Digite O frete? "))
        total = fucoes.calcular_total(valor, frete)
        print(f"O seu valor foi de {fucoes.formatar_moeda(total)}")
    elif perg == 3:
        break
