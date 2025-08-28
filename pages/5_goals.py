import streamlit as st
import plotly.express as px
import numpy as np
import pandas as pd
from utils.utils import load_data

st.set_page_config(page_title="Análise de Gols", layout="wide")

st.title("⚽ Análise Interativa de Gols e Ataque")
st.markdown("---")

df_original = load_data()

# ALTERAÇÃO PRINCIPAL: Filtra o DataFrame para conter apenas os anos de interesse
df_original = df_original[df_original['ano'].isin([2024, 2025])].copy()

# --- Barra Lateral com Filtros ---
# (Agora as opções serão apenas 2024 e 2025)
st.sidebar.header("Filtros")
anos_disponiveis = sorted(df_original['ano'].unique())
anos_selecionados = st.sidebar.multiselect(
    'Selecione os Anos para Análise:',
    options=anos_disponiveis,
    default=anos_disponiveis
)

if not anos_selecionados:
    st.warning("Por favor, selecione pelo menos um ano para continuar.")
    st.stop()

df = df_original[df_original['ano'].isin(anos_selecionados)].copy()

# --- O restante do código permanece o mesmo ---

df['scored_goals'] = np.where(df['home_or_away'] == 'home', df['home_score'], df['away_score'])
df['conceded_goals'] = np.where(df['home_or_away'] == 'home', df['away_score'], df['home_score'])

home_games_df = df[df['home_or_away'] == 'home'].copy()
away_games_df = df[df['home_or_away'] == 'away'].copy()
# Preparação de dados para a análise CASA
home_scored_df = home_games_df[['ano', 'scored_goals']].rename(columns={'scored_goals': 'gols'})
home_scored_df['tipo_gol'] = 'Gols Marcados'
home_conceded_df = home_games_df[['ano', 'conceded_goals']].rename(columns={'conceded_goals': 'gols'})
home_conceded_df['tipo_gol'] = 'Gols Sofridos'
df_home_performance = pd.concat([home_scored_df, home_conceded_df], ignore_index=True)

# Preparação de dados para a análise FORA DE CASA
away_scored_df = away_games_df[['ano', 'scored_goals']].rename(columns={'scored_goals': 'gols'})
away_scored_df['tipo_gol'] = 'Gols Marcados'
away_conceded_df = away_games_df[['ano', 'conceded_goals']].rename(columns={'conceded_goals': 'gols'})
away_conceded_df['tipo_gol'] = 'Gols Sofridos'
df_away_performance = pd.concat([away_scored_df, away_conceded_df], ignore_index=True)

st.header("Análise de Desempenho em Casa")
st.markdown("Comparativo entre gols marcados e sofridos nos jogos em casa.")

col1, col2 = st.columns([2, 1])

with col1:
    fig_home = px.box(
        df_home_performance,
        x='ano',
        y='gols',
        color='tipo_gol',
        title='Distribuição de Gols em Casa',
        labels={'ano': 'Ano', 'gols': 'Quantidade de Gols', 'tipo_gol': 'Tipo de Gol'},
        color_discrete_map={'Gols Marcados': 'limegreen', 'Gols Sofridos': 'indianred'}
    )
    st.plotly_chart(fig_home, use_container_width=True)

with col2:
    st.subheader("Desvio Padrão (Casa)")
    std_dev_home = df_home_performance.groupby(['ano', 'tipo_gol'])['gols'].std().unstack()
    st.dataframe(std_dev_home.style.format("{:.2f}"))

st.divider()

st.header("Análise de Desempenho Fora de Casa")
st.markdown("Comparativo entre gols marcados e sofridos nos jogos fora de casa.")

col3, col4 = st.columns([2, 1])

with col3:
    fig_away = px.box(
        df_away_performance,
        x='ano',
        y='gols',
        color='tipo_gol',
        title='Distribuição de Gols Fora de Casa',
        labels={'ano': 'Ano', 'gols': 'Quantidade de Gols', 'tipo_gol': 'Tipo de Gol'},
        color_discrete_map={'Gols Marcados': 'limegreen', 'Gols Sofridos': 'indianred'}
    )
    st.plotly_chart(fig_away, use_container_width=True)

with col4:
    st.subheader("Desvio Padrão (Fora)")
    std_dev_away = df_away_performance.groupby(['ano', 'tipo_gol'])['gols'].std().unstack()
    st.dataframe(std_dev_away.style.format("{:.2f}"))

st.markdown("""
### Análise de Desempenho: 2024 vs. 2025

Observando os dados, nota-se uma clara evolução no desempenho da equipe entre 2024 e 2025, passando de um ano de vulnerabilidade para um de consolidação e força, especialmente em casa.

**Em 2024, a equipe enfrentou desafios defensivos significativos.** A média de gols sofridos foi igual ou superior à de gols marcados, indicando um balanço negativo e dificuldade em proteger a própria baliza. Essa tendência se confirma ao analisar os extremos: nos 25% dos jogos com mais gols, a quantidade de gols sofridos ainda se manteve igual ou maior que a de gols marcados, sugerindo que mesmo em partidas mais abertas, a defesa não conseguia compensar o esforço do ataque.

**O ano de 2025, por sua vez, representa uma virada de chave, marcada pela solidez em casa.** A média geral de gols sofridos caiu, tornando-se inferior à de gols marcados e sinalizando um maior equilíbrio. O destaque é o desempenho como mandante: em pelo menos metade dos jogos em casa, a equipe marcou um ou mais gols, mostrando consistência ofensiva. Ao mesmo tempo, em 50% dessas mesmas partidas, o time não sofreu nenhum gol (mediana de gols sofridos menor que 1), transformando seu estádio em uma verdadeira fortaleza e estabelecendo uma base sólida para resultados positivos.
""")