import streamlit as st
import Home
import usuarios
import Dash_de_Vendas
import acoes
import dados_painel

st.sidebar.title("Menu")
pagina = st.sidebar.radio("Navegue:", ["Home", "usuarios", "Dash de Vendas", "Ações ITUB4", "Painel de dados"])

if pagina == "Home":
    Home.app()
elif pagina == "usuarios":
    usuarios.app()
elif pagina == "Dash de Vendas":
    Dash_de_Vendas.app()
elif pagina == "Ações ITUB4":
    acoes.app()
elif pagina == "Painel de dados":
    dados_painel.app()
