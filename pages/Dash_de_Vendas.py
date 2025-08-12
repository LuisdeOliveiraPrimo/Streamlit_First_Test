import streamlit as st
import pandas as pd

def app():
    st.title("Data Base")
    st.write("Conteúdo da Data Base")

    # Entrada do usuário para limite de linhas
    limite = st.number_input("Quantas linhas mostrar?", min_value=1, max_value=10000, value=10)

    # Lê o Excel
    df = pd.read_excel(
        'C:\\Users\\luiso\\OneDrive\\Desktop\\Streamlitt\\bases\\vendas.xlsx'
    )

    # Limita a quantidade de linhas
    df_limite = df.head(limite)

    # Mostra a tabela
    st.dataframe(df_limite)

    # --- Gráfico de vendas por cidade (com base no limite) ---
    if "cidade" in df_limite.columns:
        vendas_por_cidade = df_limite["cidade"].value_counts()
        st.subheader("Número de registros por cidade")
        st.bar_chart(vendas_por_cidade)
    else:
        st.warning("A coluna 'cidade' não foi encontrada no arquivo Excel.")

    # --- Gráfico de faturamento por data (com base no limite) ---
    if "data" in df_limite.columns and "preco" in df_limite.columns:
        df_limite["data"] = pd.to_datetime(df_limite["data"], dayfirst=True, errors="coerce")
        faturamento_por_data = df_limite.groupby("data")["preco"].sum().reset_index()
        st.subheader("Faturamento por Data (apenas nas linhas mostradas)")
        st.line_chart(faturamento_por_data.set_index("data"))
    else:
        st.warning("Colunas 'data' e/ou 'preco' não encontradas.")

if __name__ == "__main__":
    app()
