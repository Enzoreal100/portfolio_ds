import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import utils.utils as utils

# Configuração da página
st.set_page_config(layout="wide")
st.title("🤺 Análise de Duelos e Defesas 🥅")

df_original = utils.load_data()

df_original = df_original[df_original['ano'].isin([2024, 2025])].copy()

st.sidebar.header("Filtros")
anos_disponiveis = sorted(df_original['ano'].unique())
anos_selecionados = st.sidebar.multiselect(
    'Selecione os Anos:',
    options=anos_disponiveis,
    default=anos_disponiveis
)

if not anos_selecionados:
    st.warning("Por favor, selecione pelo menos um ano.")
    st.stop()

df = df_original[df_original['ano'].isin(anos_selecionados)].copy()

st.header("Análise de Duelos (Ganhos vs. Perdidos)")

df_duels = df.melt(
    id_vars=['ano'],
    value_vars=['statistics_duel_won', 'statistics_duel_lost'],
    var_name='tipo_duelo_raw',
    value_name='valor'
)
df_duels['tipo_duelo'] = df_duels['tipo_duelo_raw'].map({
    'statistics_duel_won': 'Ganhos',
    'statistics_duel_lost': 'Perdidos'
})

col1, col2 = st.columns([2, 1])

with col1:
    fig_duels = px.box(
        df_duels,
        x='ano',
        y='valor',
        color='tipo_duelo',
        title='Distribuição de Duelos por Ano',
        labels={'ano': 'Ano', 'valor': 'Quantidade de Duelos', 'tipo_duelo': 'Tipo de Duelo'},
        color_discrete_map={'Ganhos': 'skyblue', 'Perdidos': 'salmon'}
    )
    fig_duels.update_traces(boxmean=True)
    st.plotly_chart(fig_duels, use_container_width=True)

with col2:
    st.subheader("Desvio Padrão")
    std_dev_duels = df_duels.groupby(['ano', 'tipo_duelo'])['valor'].std().unstack()
    st.dataframe(std_dev_duels.style.format("{:.2f}"))

    st.subheader("Totais de Duelos por Ano")
    df['total_duels'] = df['statistics_duel_won'] + df['statistics_duel_lost']
    total_duels_ano = df.groupby('ano')['total_duels'].sum()
    st.dataframe(total_duels_ano)

st.divider()

st.header("Análise de Defesas do Goleiro")

df_saves = df[['ano', 'statistics_saves']].rename(columns={'statistics_saves': 'valor'})

col3, col4 = st.columns([2, 1])

with col3:
    fig_saves = px.box(
        df_saves,
        x='ano',
        y='valor',
        title='Distribuição de Defesas do Goleiro por Ano',
        labels={'ano': 'Ano', 'valor': 'Defesas por Jogo'}
    )
    fig_saves.update_traces(boxmean=True)
    st.plotly_chart(fig_saves, use_container_width=True)

with col4:
    st.subheader("Desvio Padrão")
    std_dev_saves = df_saves.groupby('ano')['valor'].std()
    st.dataframe(std_dev_saves.to_frame(name='Desvio Padrão').style.format("{:.2f}"))

    st.subheader("Total de Defesas por Ano")
    total_saves_ano = df.groupby('ano')['statistics_saves'].sum()
    st.dataframe(total_saves_ano.to_frame(name='Total de Defesas'))

st.markdown("""
    ### Defesa Passiva em 2024

    A análise de 2024 revela uma **armadilha tática**: apesar da baixa média de duelos perdidos, o menor volume total de disputas de bola aponta para uma defesa passiva que cedia espaço ao adversário. Essa falta de combate direto resultava em mais finalizações da equipe oponente, o que **sobrecarregou visivelmente o goleiro** do Ituano.

    Portanto, o alto número de defesas em 2024 não foi um mérito isolado, mas sim o sintoma de um sistema defensivo **permissivo e excessivamente dependente** das intervenções de seu goleiro para evitar gols.
""")