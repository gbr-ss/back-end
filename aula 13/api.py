from fastapi import FastAPI
# pip install fastapi unicorn

#Rodar o servidor - codigo
#python -m uvicorn api:app --reload

#Criar uma instância -subir a aplicação
app=FastAPI(title="Exemplo de fastapi")

#Crirar um endpoint - caminho da api 
#Decorar o caminho da api
@app.get("/")
def home():
    return{"mensagem": "Quero café"}

#endpoint com parãmetro type hínt=str
@app.get("/saudacao/{nome}")
def saudacao( nome:str ):
    return {"mensagem": f"Olá, {nome}"}