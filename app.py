import streamlit as st

st.set_page_config(
    page_title="Home",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

pg = st.navigation(
    {
        "Principal": [
            st.Page("pages/1_home.py", title="Home", icon="🏠"),
        ],
        "Sobre Mim": [
            st.Page("pages/2_experience.py", title="Formação e Experiência", icon="🎓"),
            st.Page("pages/3_skills.py", title="Skills", icon="🛠️"),
        ],
        "Análise de Dados Ituano": [
            st.Page("pages/4_about_analysis.py", title="Sobre a Análise", icon="ℹ️"),
            st.Page("pages/5_goals.py", title="Análise de Gols", icon="⚽"),
            st.Page("pages/6_defense.py", title="Análise de Defesa", icon="🛡️"),
            st.Page("pages/7_attack.py", title="Análise do Ataque", icon="⚔️"),
            st.Page("pages/8_conclusion.py", title="Conclusão", icon='🏁')
        ]
    }
).run()