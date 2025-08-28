import streamlit as st

st.set_page_config(layout="wide")
st.title("🏁 Conclusão")

st.markdown('''
  Com base na análise dos dados fornecidos, podemos extrair conclusões valiosas sobre o desempenho do Ituano, comparando as temporadas de 2024 e 2025. A análise foca, em particular, na evolução da equipe no que tange à criação de oportunidades de gol, metrificada pelo número de "passes importantes" por partida.

  ### **Conclusão da Análise de Desempenho do Ituano: Temporadas 2024 vs. 2025**

  A análise de dados revela uma melhora estatisticamente significativa na performance ofensiva do Ituano na temporada de 2025 em comparação com 2024, evidenciada pelo aumento na média de passes importantes por jogo. Este indicador, que reflete diretamente a capacidade da equipe em criar chances claras de gol, mostra que o time não só se tornou mais ativo ofensivamente, como também mais efetivo na construção de jogadas perigosas.

  #### **Insights e Evidências:**

  1.  **Aumento na Média de Passes Importantes:** A comparação direta entre as duas temporadas, através do gráfico de distribuição de passes, aponta para uma média superior em 2025. É notável que 50% dos dados de 2025 se encontram acima da mediana de 2024, o que sugere uma consistência maior na criação de jogadas de ataque na temporada mais recente.

  2.  **Validação Estatística da Melhora:** Para garantir que o aumento observado não fosse fruto do acaso, a análise "Like-for-Like" (comparando os 15 primeiros jogos de cada temporada) foi crucial. Mesmo considerando o pior cenário do intervalo de confiança para a média de passes em 2025, o valor ainda se mantém superior ao pior cenário de 2024. Isso reforça a tese de que a melhora no desempenho é real e consistente.

  3.  **Significância Estatística Comprovada:** A aplicação do teste t de Student, uma ferramenta estatística robusta para comparação de médias, corroborou as observações anteriores. Com um p-valor de 0.0004, que é significativamente menor que o nível de significância de 0.05, a análise nos permite rejeitar a hipótese de que as médias de passes importantes das duas temporadas são iguais. Em termos práticos, isso significa que a diferença observada é estatisticamente significativa e não uma mera variação aleatória.

  Em suma, a análise de dados, apoiada por visualizações gráficas e testes estatísticos, conclui que o Ituano de 2025 apresenta uma evolução notável em sua capacidade de criar oportunidades de gol através de passes importantes. A equipe demonstra ser mais proativa e eficiente, com uma melhora que não é apenas perceptível, mas também estatisticamente comprovada.
''')