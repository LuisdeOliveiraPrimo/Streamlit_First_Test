# dashboard_billing.py
import streamlit as st
import pandas as pd

def app():
    #  Dados de exemplo
    # Resumo geral
    dados_resumo = [
        ["Período Apurado", "dd/mm/aaaa até dd/mm/aaaa", "", ""],
        ["Consumo mínimo", "R$", 250.00, ""],
        ["Valor Total Apurado dos Serviços", "R$", 231.45, ""],
        ["Registro Duplicata - Valor por faixa", "R$", 12.00, 1.80],
        ["Registro Duplicata - %Valor do Ativo", "R$", 0.50, ""],
        ["Registro CCB - Valor Variável por faixa", "R$", 0.95, ""],
        ["Registro CCB - Saldo em Carteira", "R$", 6.40, ""],
        ["Registro Nota Promissória - Valor por faixa", "R$", 12.00, 1.80],
        ["Registro Nota Promissória - %Valor do Ativo", "R$", 20.00, ""],
        ["Consulta Unicidade", "R$", 10.00, 150.00],
        ["Emissão Certidão", "R$", 2.00, 30.00],
        ["Alteração/Cancelamento", "R$", 45.00, 20.00],
    ]
    df_resumo = pd.DataFrame(dados_resumo, columns=["Descrição", "Moeda", "Valor Padrão", "Valor Reduzido"])

    # Dados detalhados por ativo
    detalhe_ccb = pd.DataFrame([
        ["CCB", "02/05/2024", "comprometido", "123456789012345678901234"],
        ["CCB", "10/05/2024", "não comprometido", "123456789012345678901234"]
    ], columns=["Tipo de Ativo", "Data da consulta", "Status da consulta", "IPOC"])

    detalhe_duplicata = pd.DataFrame([
        ["Duplicata", "05/05/2024", "registrada", "987654321098765432109876"],
        ["Duplicata", "08/05/2024", "cancelada", "987654321098765432109876"]
    ], columns=["Tipo de Ativo", "Data", "Status", "Código"])

    detalhe_np = pd.DataFrame([
        ["Nota Promissória", "06/05/2024", "registrada", "1928374655647382910"],
        ["Nota Promissória", "09/05/2024", "em aberto", "1928374655647382910"]
    ], columns=["Tipo de Ativo", "Data", "Status", "Código"])

    # Layout Streamlit 
    st.set_page_config(page_title="Relatório Analítico Billing", layout="wide")

    # Filtros
    col1, col2 = st.columns(2)
    with col1:
        periodo = st.date_input("Período Apurado")
    with col2:
        ativo = st.selectbox("Tipo de Ativo", ["Todos", "Duplicata", "CCB", "Nota Promissória"])

    st.markdown("---")

    # Painel inicial
    if ativo == "Todos":
        st.subheader("Resumo Geral")
        st.dataframe(df_resumo, use_container_width=True)

        st.markdown("### Detalhar por ativo:")
        col_a, col_b, col_c = st.columns(3)
        with col_a:
            if st.button("📄 Duplicata"):
                st.session_state["ativo_selecionado"] = "Duplicata"
        with col_b:
            if st.button("🏦 CCB"):
                st.session_state["ativo_selecionado"] = "CCB"
        with col_c:
            if st.button("📝 Nota Promissória"):
                st.session_state["ativo_selecionado"] = "Nota Promissória"

    # Painel detalhado
    if ativo != "Todos" or "ativo_selecionado" in st.session_state:
        ativo_detalhe = ativo if ativo != "Todos" else st.session_state.get("ativo_selecionado", None)
        if ativo_detalhe:
            st.subheader(f"Detalhes do Ativo: {ativo_detalhe}")
            if ativo_detalhe == "CCB":
                st.dataframe(detalhe_ccb, use_container_width=True)
            elif ativo_detalhe == "Duplicata":  
                st.dataframe(detalhe_duplicata, use_container_width=True)
            elif ativo_detalhe == "Nota Promissória":
                st.dataframe(detalhe_np, use_container_width=True)

# Executa a aplicação
if __name__ == "__main__":
    app()