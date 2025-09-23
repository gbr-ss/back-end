while True:
    try:
        numero = int(input("Digite um número:"))
    except ValueError:
        print("Digite numero não letra")
    finally:
        print(f"Seu numero foi{numero}")
