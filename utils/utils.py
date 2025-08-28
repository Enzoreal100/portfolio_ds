import streamlit as st
import pandas as pd

@st.cache_data
def load_data():
    df = pd.read_csv('data/dados-completos-Ituano.csv')
    remove_cols = [
        'statistics_penalty_won', 'statistics_error_lead_to_a_goal',
        'statistics_penalty_miss', 'statistics_own_goals',
        'statistics_penalty_save', 'statistics_penalty_shootout_save',
        'statistics_penalty_shootout_goal', 'statistics_penalty_shootout_miss',
        'statistics_error_lead_to_a_shot', 'statistics_last_man_tackle',
        'statistics_expected_goals', 'statistics_expected_assists',
        'statistics_hit_woodwork', 'statistics_clearance_off_line',
        'statistics_penalty_conceded'
    ]
    df.drop(columns=remove_cols, axis=1, inplace=True, errors='ignore')
    df_filtered = df[df['time_alvo'] == 'Ituano'].copy()

    return df_filtered