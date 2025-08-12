import streamlit as st
import pandas as pd 
import yfinance as yf

def carregar_dados(empresa):
    dados_acao = yf.Ticker(empresa)
    cotacao_acao = dados_acao.history(start="2010-01-01", end="2024-12-01")
    return cotacao_acao

def app():
    st.title("Preço de ações do ITAU")
    st.write("O gráfico abaixo mostra as ações do Itaú (ITUB4) ao longo dos anos")

    # Carregar dados
    dados_carregados = carregar_dados("ITUB4.SA")  # Use .SA para ações brasileiras no Yahoo Finance
    
    # Exibir tabela
    st.dataframe(dados_carregados)

    # Exibir gráfico
    st.line_chart(dados_carregados["Close"])

# Executar o app
if __name__ == "__main__":
    app()
