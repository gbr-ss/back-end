#importar a biblioteca sqlite3
import sqlite3

#Criar uma conexão com o banco de dados chamado "escola.db"
conexao = sqlite3.connect("escola.db")

#Criar um objeto "Cursor" server para executar is cinabdis SQl
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS alunos(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,        
    idade INTEGER,
    curso TEXT           
               )

""")
print("Tabela criada com sucesso!")


#Inserir um aluno no banco de dados 
nome = input("Digite o nome do aluno que deseja cadastrar: ")
cursor.execute("""
INSERT INTO alunos (nome, idade, curso)
VALUES (?,?,?)
""", (nome, 20, "Medicina")                                           
)
#Precisamos confirmar as alterações no banco de dados
conexao.commit()