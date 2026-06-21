# Importa as bibliotecas necessárias
import os                        # Interação com o sistema operacional (pastas, arquivos e caminhos)
import streamlit as st           # Criação de aplicativos web e dashboards interativos de forma rápida
import pandas as pd              # Manipulação, leitura e análise estruturada de dados (tabelas/DataFrames)
import plotly.express as px      # Criação de gráficos interativos, dinâmicos e visuais modernos

# Deixa a página mais larga para mostrar os gráficos melhor
st.set_page_config(layout="wide")

# 1. Descobre o caminho exato da pasta onde este 'app.py' está guardado
pasta_atual = os.path.dirname(os.path.abspath(__file__))

# 2. Cria o caminho correto usando os nomes REAIS e EXATOS dos arquivos
caminho_reviews = os.path.join(pasta_atual, "datasets", "customer reviews.csv")
caminho_books = os.path.join(pasta_atual, "datasets", "Top-100 Trending Books.csv")

# 3. Importa as bases de dados
df_reviews = pd.read_csv(caminho_reviews)
df_top100_books = pd.read_csv(caminho_books)

# Define o título da aplicação
st.title("Dashboard de Livros - Marley IT Solutions")

# Define o intervalo de preços
price_max = df_top100_books["book price"].max()
price_min = df_top100_books["book price"].min()

# Cria um slider na barra lateral para o usuário escolher o preço máximo
max_price = st.sidebar.slider("Price Range", price_min, price_max, price_max)
df_books = df_top100_books[df_top100_books["book price"] <= max_price]
df_books

# Cria os gráficos usando Plotly Express
fig = px.bar(df_books["year of publication"].value_counts())
fig2 = px.histogram(df_books["book price"])

# Organiza os gráficos em colunas usando Streamlit
col1, col2 = st.columns(2)
# Exibe os gráficos nas colunas usando Streamlit e Plotly Express
col1.plotly_chart(fig)
col2.plotly_chart(fig2)



# Finaliza a aplicação com um rodapé
st.markdown("---")
st.caption("Dashboard de Livros - Marley IT Solutions")