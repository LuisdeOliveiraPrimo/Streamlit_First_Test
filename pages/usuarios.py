# area1.py
import streamlit as st
import pandas as pd

def app():
    st.title("Essa área registra todos os usuários")

    # Lê o Excel
    df = pd.read_excel(
        "C:\\Users\\luiso\\OneDrive\\Desktop\\Streamlitt\\bases\\usuarios.xlsx"
    )

    # Exibe a tabela no Streamlit
    st.dataframe(df)

# Executa a aplicação
if __name__ == "__main__":
    app()
