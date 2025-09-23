#Validação de entrada de dados
#Validar se está dentro de um intervalo
def validar_intervalo(numero, minimo=1, maximo=10):
    if numero < minimo or numero > maximo:
        print(f"Erro: o número deve estar entre {minimo} e {maximo}!")
        return False
    return True

while True:
    entrada = input("Digite um número de 1 a 10: ")
    if entrada.isdigit():
        numero = int(entrada)
        if validar_intervalo(numero):
            print(f"Número {numero} aceito!")
            break
    else:
        print("Erro: digite apenas números!")

# Validar se não está vazio
def validar_vazio(texto):
    if len(texto.strip()) == 0:
        print("Erro: o campo não pode estar vazio!")
        return False
    return True

while True:
    nome = input("Digite seu nome: ")
    if validar_vazio(nome):
        print(f"Bem-vindo, {nome}!")
        break

def validar_tamanho(texto, maximo=5):
  if len(texto) > maximo:
    print(f'O texto deve conter no máximo {maximo} caracteres! ')
  else:
    return True

while True:
  texto = input("informe um texto com 5 caracteres no máximo: ")
  if validar_tamanho(texto):
    print("Cadastrado com sucesso! ")
    break

# Validar apenas letras
def validar_letras(texto):
    if texto.isalpha():
        return True
    else:
        print("Erro: digite apenas letras!")
        return False

while True:
    nome = input("Digite apenas letras para o nome: ")
    if validar_letras(nome):
        print(f"Nome {nome} cadastrado!")
        break

# Validar senha com tamanho mínimo
def validar_senha(senha, minimo=6):
    if len(senha) < minimo:
        print(f"Erro: a senha deve ter pelo menos {minimo} caracteres!")
        return False
    return True

while True:
    senha = input("Crie sua senha: ")
    if validar_senha(senha):
        print("Senha cadastrada com sucesso!")
        break

# Validar escolha em um menu
def validar_opcao(opcao, opcoes_validas):
    if opcao in opcoes_validas:
        return True
    else:
        print(f"Erro: escolha uma opção válida {opcoes_validas}")
        return False

while True:
    print("Menu: [1] Cadastrar [2] Listar [3] Sair")
    escolha = input("Digite sua opção: ")
    if validar_opcao(escolha, ["1", "2", "3"]):
        print(f"Você escolheu a opção {escolha}")
        break




def validar_opcao():
    opcao = int(input("Escolha a operação: "))
    while opcao not in [1, 2, 3, 4, 5, 0]:
        print("Opção inválida! Digite novamente.")
        opcao = int(input("Escolha a operação: "))
    return opcao

def validar_elementos(texto, lista):
  if texto.upper() in lista:
    return True
  else:
    print(f"opção inválida, veja as opções disponivel.")
  for item in lista:
    print(item, end=", ")

while True:
  lista = ['CARRO', 'NAVIO', 'ONIBUS', 'AVIAO', 'MOTO', 'BIKE']
  resposta = input("Informe um meio de transporte ").upper()
  if validar_elementos(resposta, lista):
    print("Boa viagem!!!")
    break