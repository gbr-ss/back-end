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