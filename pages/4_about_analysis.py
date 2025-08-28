import streamlit as st
from utils.utils import load_data

st.set_page_config(page_title="Sobre a Análise", layout="wide")

st.title("ℹ️ Sobre a Análise de Dados do Ituano")
st.markdown("---")

st.header("Apresentação dos Dados e Tipos de Variáveis")
st.write(
    "O conjunto de dados utilizado é sobre o desempenho do time de futebol Ituano, abrangendo as temporadas de 2024 e 2025. Ele contém informações detalhadas sobre cada partida e as estatísticas individuais dos jogadores."
)

st.subheader("Tipos de Variáveis (Exemplos):")
st.write(
    """
    - **Qualitativa Nominal:** `time_alvo`, `home_team`, `away_team` (Nomes que não possuem uma ordem intrínseca).
    - **Qualitativa Ordinal:** `ano` (Categorias que possuem uma ordem, como 2024 antes de 2025).
    - **Quantitativa Discreta:** `home_score`, `away_score`, `statistics_total_pass` (Valores numéricos inteiros, contáveis).
    - **Quantitativa Contínua:** Embora não tenhamos um exemplo claro neste dataset, seriam variáveis que podem assumir qualquer valor dentro de um intervalo, como a altura de um jogador (ex: 1.82m).
    """
)

st.subheader("Principais Perguntas de Análise:")
st.write(
    """
    1.  Como a defesa do Ituano se comportou em 2024 em comparação com 2025?
    2.  O saldo de gols do Ituano em 2025 foi superior ao de 2024?
    3.  O ataque do time em 2025 foi mais forte que o de 2024?
    4.  Houve uma melhora geral no desempenho do time em 2025?
    """
)

st.header("Amostra dos Dados")
st.dataframe(load_data().head())