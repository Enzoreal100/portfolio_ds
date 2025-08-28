import streamlit as st

st.set_page_config(layout="wide")

st.title("Formação Acadêmica e Experiência Profissional")

col_info, col_foto = st.columns([2, 1])

with col_info:
    st.markdown("---")

    st.header("Formação")
    st.write(
        """
        - **Eng. de Software** | FIAP | 12/2027
        """
    )

    st.header("Certificações")
    st.write(
        """
        - **Jornada Python** | Hashtag Treinamentos | 2024
        - (Em curso) **AWS Cloud Pratictioner** | Amazon AWS | 2025
        """
    )

    st.header("Experiência")
    st.write(
        """
        **Estagiário de Desenvolvimento de Software** | MadeInWeb | Mar 2025 - Atual
         - Participei ativamente do desenvolvimento Frontend e Backend do projeto interno de compra de gado para a JBS .
         - Fui parte do time desenvolvedor do Backend do Projeto Pecuária Transparente, que tem como objetivo o controle e fiscalização de fazendas em território brasileiro.


        **Co-founder & eSports Manager** | VL-Esports | Set 2020 - Ago 2022
         - Participei ativamente no setor de eSports, sendo o principal responsável na organização do mesmo e atuando na parte administrativa de todo o setor.
         - Fui responsável por buscar novos talentos, bem-estar dos atletas e evolução dos mesmos na instituição.
        """
    )

with col_foto:
    st.write("")
    st.write("")
    st.write("")
    st.write("")
    st.write("")
    st.write("")
    st.write("")
    st.write("")
    st.write("")
    st.write("")
    st.write("")
    st.write("")
    st.image("assets/eu.jpg", caption="Esse sou eu :)", width=250)