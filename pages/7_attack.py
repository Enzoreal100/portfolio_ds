import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import scipy.stats as st_sci 
import utils.utils as utils

st.set_page_config(layout="wide")
st.title("📊 Análise Tática e Estatística Comparativa")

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

tab1, tab2 = st.tabs(["🎯 Análise de Chutes", "🔑 Análise de Passes-Chave"])

with tab1:
    st.header("Distribuição de Chutes por Jogo")

    df['statistics_on_target_scoring_attempt'] = df['statistics_on_target_scoring_attempt'].fillna(0)
    df['statistics_shot_off_target'] = df['statistics_shot_off_target'].fillna(0)

    df_agregado_por_jogo = df.groupby(['ano', 'jogo']).agg({
        'statistics_on_target_scoring_attempt': 'sum',
        'statistics_shot_off_target': 'sum'
    }).reset_index()

    df_long = pd.melt(df_agregado_por_jogo,
                      id_vars=['ano', 'jogo'],
                      value_vars=['statistics_on_target_scoring_attempt', 'statistics_shot_off_target'],
                      var_name='tipo_chute',
                      value_name='quantidade')

    df_long['tipo_chute'] = df_long['tipo_chute'].replace({
        'statistics_on_target_scoring_attempt': 'Chutes no Gol',
        'statistics_shot_off_target': 'Chutes Fora do Gol'
    })

    col1, col2 = st.columns([2, 1])
    with col1:
        fig_chutes = px.box(df_long, x='ano', y='quantidade', color='tipo_chute',
                            title='Boxplot de Chutes do Time por Jogo',
                            labels={'quantidade': 'Total de Chutes na Partida', 'ano': 'Ano', 'tipo_chute': 'Tipo de Chute'},
                            color_discrete_map={'Chutes no Gol': '#4CAF50', 'Chutes Fora do Gol': '#F44336'})
        fig_chutes.update_traces(boxmean=True)
        st.plotly_chart(fig_chutes, use_container_width=True)

    with col2:
        st.subheader("Desvio Padrão dos Chutes")
        std_dev_chutes = df_long.groupby(['ano', 'tipo_chute'])['quantidade'].std().unstack()
        st.dataframe(std_dev_chutes.style.format("{:.2f}"))

    st.markdown('''
        Podemos perceber com base no Boxplot de Chutes do time Por Jogo, que a média de chutes ao gol que acertam a baliza é maior nos anos de 2025 e 2024, nos informando que o time do Ituano aposta em uma tática mais ativa do que reativa, encarando mais ataques e chutando mais ao gol. Deixando claro um time que disputa mais a bola e também chuta mais ao gol.
    ''')

with tab2:
    st.header("Análise de Passes-Chave (Key Passes)")
    df['statistics_key_pass'] = df['statistics_key_pass'].fillna(0)
    df_agregado_passes = df.groupby(['ano', 'jogo']).agg({'statistics_key_pass': 'sum'}).reset_index()

    st.subheader("Distribuição Geral de Passes-Chave por Jogo")
    fig_passes_box = px.box(df_agregado_passes, x='ano', y='statistics_key_pass',
                             title='Distribuição de Passes-Chave por Jogo',
                             labels={'statistics_key_pass': 'Total de Passes-Chave na Partida', 'ano': 'Ano'})
    fig_passes_box.update_traces(boxmean=True)
    st.plotly_chart(fig_passes_box, use_container_width=True)

    st.divider()

    st.subheader("Comparação 'Like-for-Like' da Média de Passes-Chave")
    max_jogos_2025 = df_agregado_passes[df_agregado_passes['ano'] == 2025]['jogo'].max() if 2025 in df_agregado_passes['ano'].unique() else 0

    if max_jogos_2025 > 0:
        df_comparavel = df_agregado_passes[df_agregado_passes['jogo'] <= max_jogos_2025]

        summary_data = []
        for ano in df_comparavel['ano'].unique():
            passes_ano = df_comparavel[df_comparavel['ano'] == ano]['statistics_key_pass']
            mean = np.mean(passes_ano)
            conf_int = st_sci.t.interval(confidence=0.95, df=len(passes_ano)-1, loc=mean, scale=st_sci.sem(passes_ano))
            error = (conf_int[1] - conf_int[0]) / 2
            summary_data.append({'Ano': ano, 'Média de Passes': mean, 'Erro': error})

        data_plot = pd.DataFrame(summary_data)

        fig_passes_bar = px.bar(data_plot, x='Ano', y='Média de Passes', error_y='Erro',
                                 title=f'Média de Passes-Chave por Jogo (Até o Jogo {max_jogos_2025})',
                                 text_auto='.2f',
                                 labels={'Média de Passes': 'Média de Passes-Chave (+/- 95% IC)'})
        fig_passes_bar.update_layout(xaxis=dict(type='category'))
        st.plotly_chart(fig_passes_bar, use_container_width=True)
    else:
        st.info("Não há dados suficientes de 2025 para uma comparação 'Like-for-Like'.")
    st.header("Análise Comparativa com Teste t de Student")

    max_jogos_comparaveis = min(
        df[df['ano'] == 2024]['jogo'].max() if 2024 in df['ano'].unique() else 0,
        df[df['ano'] == 2025]['jogo'].max() if 2025 in df['ano'].unique() else 0
    )
    
    num_jogos = st.slider(
        "Selecione o número de jogos para comparar:",
        min_value=1,
        max_value=int(max_jogos_comparaveis),
        value=int(max_jogos_comparaveis),
        step=1
    )

    metrics_to_test = [
        'statistics_goals',
        'statistics_on_target_scoring_attempt',
        'statistics_key_pass',
        'statistics_duel_won',
        'statistics_interception_won'
    ]
    alpha = 0.05
    
    results = []

    if max_jogos_comparaveis > 0:
        df_2024_base = df[(df['ano'] == 2024) & (df['jogo'] <= num_jogos)]
        df_2025_base = df[(df['ano'] == 2025) & (df['jogo'] <= num_jogos)]

        for metrica in metrics_to_test:
            amostra_2024 = df_2024_base.groupby('jogo')[metrica].sum().dropna()
            amostra_2025 = df_2025_base.groupby('jogo')[metrica].sum().dropna()

            if len(amostra_2024) > 1 and len(amostra_2025) > 1:
                t_statistic, p_value = st_sci.ttest_ind(amostra_2024, amostra_2025)
                resultado = "Diferença Significativa" if p_value < alpha else "Não Significativa"
                
                results.append({
                    'Métrica': metrica,
                    'Média 2024': amostra_2024.mean(),
                    'Média 2025': amostra_2025.mean(),
                    'P-valor': p_value,
                    'Resultado (α=0.05)': resultado
                })

        df_results = pd.DataFrame(results)
        
        st.subheader(f"Resultados do Teste t (Comparando os Primeiros {num_jogos} Jogos)")
        
        def highlight_significant(s):
            return ['background-color: #90EE90' if 'Significativa' in v else '' for v in s]

        st.dataframe(
            df_results.style.format({
                'Média 2024': '{:.2f}',
                'Média 2025': '{:.2f}',
                'P-valor': '{:.4f}',
            }).apply(highlight_significant, subset=['Resultado (α=0.05)']),
            use_container_width=True
        )
    else:
        st.error("Não há jogos suficientes em ambos os anos (2024 e 2025) para realizar o teste.")