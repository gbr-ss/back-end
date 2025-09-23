biblioteca = {
1: {"titulo": "Python Básico", "autor": "Gabriel",
"disponivel": True},
2: {"titulo": "Lógica de Programação", "autor": "Valdinei",
"disponivel": False},
3: {"titulo": "Algoritmos", "autor": "James", "disponivel":
True}
}
def consultar_livro(id):
    try:
        print(biblioteca[id])
    except KeyError:
        print("Não Existe esse id")
def adicionar_livro(id, titulo, autor):
    try:
        biblioteca[id] = {"titulo": titulo, "autor": autor, "disponivel":True}
                
    except KeyError:
        print("O id ja existe!")
def atualizar_livro(id, titulo=None, autor=None):
    try:
        if titulo:
            biblioteca[id]["titulo"] = titulo
        if autor:   
            biblioteca[id]["autor"] = autor
    except KeyError:
        print("Não Existe esse id!")
def deletar_livro(id):
    try:  
        del biblioteca[id]
    except KeyError:
        print("Livro não encontrado")
def deletar_livro(id):
    try:  
        del biblioteca[id]
    except KeyError:
        print("Livro não encontrado")
while True:
    perg=int(input("-----Menu-----\n1-consultar Biblioteca\n2-adicionar algum livroa biblioteca\n3-atualizar algum livro\n4-deletar algum livro\nR: "))
    if perg == 1:
        print(consultar_livro(id = int(input("Digite o ID do livro para consulta: "))))
        
    elif perg == 2:
        id = int(input("Digite o novo ID: "))
        titulo = input("Digite o título do livro: ")
        autor = input("Digite o autor do livro: ")
        adicionar_livro(id, titulo, autor)
    elif perg == 3:
        id = int(input("Digite o ID do livro a atualizar: "))
        titulo = input("Novo título (deixe vazio para manter): ")
        autor = input("Novo autor (deixe vazio para manter): ")
        atualizar_livro(id, titulo, autor:)

    elif perg == 4:

    else:
         break
