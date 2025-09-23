#Instalar a biblioteca
#pip install streamlit

#Importar a biblioteca streamlit
import streamlit as st

#Rodar o código com streamlit
# python -m streamlit run aula_streamlit.py

#Título da pagina
st.title("Calculadora Senai")

#Entranda de dados
num1 = st.number_input("Digite o primeiro número:", value=0.0)
num2 = st.number_input("Digite o segundo número:", value=0.0)

operacao = st.selectbox(
    "Escolha a operação:",
    options=("Soma","Subtração", "Multiplicação", "Divisão")
    )

if st.button("Calcular"):
    if operacao == "Soma":
        st.success(f"O resultado da soma é {num1 + num2}")
    elif operacao == "Subtração":
        st.success(f"O resultado da subtração é {num1 - num2}")
    elif operacao == "Divisão":
        if num2 == 0:
            st.error("Não é possivel dividir por zero!")
        else:
            st.success(f"O resultado da divisão é {num1 / num2}")
    elif operacao == "Multiplicação":
        st.success(f"O resultado da multiplicação é {num1 * num2}")