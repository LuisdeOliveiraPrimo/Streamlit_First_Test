import streamlit as st
import pages.Home
import pages.usuarios
import pages.Dash_de_Vendas
import pages.acoes
import pages.dados_painel

st.sidebar.title("Menu")
pagina = st.sidebar.radio("Navegue:", ["Home", "usuarios", "Dash de Vendas", "Ações ITUB4", "Painel de dados"])

if pagina == "Home":
    pages.Home.app()
elif pagina == "usuarios":
    pages.usuarios.app()
elif pagina == "Dash de Vendas":
    pages.Dash_de_Vendas.app()
elif pagina == "Ações ITUB4":
    pages.acoes.app()
elif pagina == "Painel de dados":
    pages.dados_painel.app()
