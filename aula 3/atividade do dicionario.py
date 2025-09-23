Personagens = {
    1:{
         "Nome": "Emilly",
         "Classe":23,
         "Nivel": 7,
         "Vida": 4,
         "Mana": 4       
    }
}

while True:
    dicionario = int(input("esse é um dicionario de personagens de rpg\nPara adicionar personagem digite - 1\nPara atualizar um personagem  digite - 2\nPara deletar personagem digite - 3\nPara ver o Personagen digite - 4\nPara ver a media de Poder do Personagen digite 5\nPara parar as perguntas digite 5\n"))
    if dicionario == 1:
        id = int(input("para adicionar o personagem me fale o id dele Ex(1):"))
        if id != Personagens:
            Nome = input("nome do personagen:\n")
            classe = input("Classe do personagen:\n")
            Nivel = int(input("Nivel do personagen:\n"))
            Vida = int(input("Vida do personagen:\n"))
            Mana = int(input("Mana do personagen:\n"))
            Personagens[id] = {
            "Nome": Nome, 
            "Classe":  classe, 
            "Nivel": Nivel, 
            "Vida": Vida, 
            "Mana": Mana
            }
            print("Lista atualizada⬇")
            print(f"-{Personagens}")
        
        elif id == Personagens:
            print("Esse personagem ja existe")
    elif dicionario == 2:
        id = int(input("para mudar o personagem me fale o id dele Ex(001):\n"))
        if id in Personagens:
            Nome = input("nome do personagen:\n")
            classe = input("Classe do personagen:\n")
            Nivel = int(input("Nivel do personagen:\n"))
            vida = int(input("Vida do personagen:\n"))
            mana = int(input("Mana do personagen:"))
            Personagens[id] = {"Nome": Nome, "Classe":  classe, "Nivel": Nivel, "Vida": vida, "Mana": mana }
        else:
            print("Personagens não existe")
    elif dicionario == 3:
        id = int(input("Para deletar o personagen me fale o id dele\n"))
        del Personagens[id]
        print("Personagen foi deletado com sucesso olhe a baixo a lista atualizada⬇")
        print(Personagens)
    elif dicionario == 4:
        for chave, valor in Personagens.items():
            print(f"Id{chave}")            
            print(f"-Nome\n{valor["Nome"]}-")            
            print(f"-Classe\n{valor["Classe"]}-")            
            print(f"-Nivel\n{valor["Nivel"]}-")            
            print(f"-Vida\n{valor["Vida"]}-")            
            print(f"-Mana\n{valor["Mana"]}-")            
           
    elif dicionario == 5:
        break