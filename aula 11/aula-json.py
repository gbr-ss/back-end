# import a biblioteca
import json
# # #String json - recebi de um sistema 
# # json_str = '{"nome": "Joana", "idade":28,"cidade": "São Paulo"}'

# # #Converter a string json em um dicionario python
# # dados = json.loads(json_str)


# # print(f"nome: {dados["nome"]}")
# # print(f"idade: {dados["idade"]}")
# # print(f"cidade:{dados["cidade"]}")

# #abrir o arquivo e carregar para um dicionario
# try:
#     with open("dados.json", "r", encoding="utf-8") as arquivo:
#         dados = json.load(arquivo)

#     print(f"Dados carregados {dados}")
# except Exception as erro:
#     print(f"Ocorreu um erro:{erro}")


#Escrevendo/gravar arquivos em json
pessoa = {
    "nome": "Yuri",
    "idade": 27,
    "cidade": "São Paulo",
    "cursos": ["Power BI", "Front-end", "SQL"]
}

#salvar os arquivos em json
with open("pessoas.json", "w", encoding="utf-8") as arquivo:
    json.dump(pessoa,arquivo, ensure_ascii=False,indent=4)

print("Arquivo salvo com sucesso!")