import streamlit as st
import os
import pandas as pd

# Deixa a página mais larga para mostrar os gráficos melhor (Deve ser o primeiro comando Streamlit)
st.set_page_config(layout="wide")

# 1. Descobre a pasta onde este arquivo está (pasta 'pages')
pasta_pages = os.path.dirname(os.path.abspath(__file__))

# 2. Sobe um nível para voltar para a raiz do projeto ('Python - Asimov')
pasta_raiz = os.path.dirname(pasta_pages)

# 3. Cria o caminho correto subindo até a raiz e entrando em 'datasets'
caminho_reviews = os.path.join(pasta_raiz, "datasets", "customer reviews.csv")
caminho_books = os.path.join(pasta_raiz, "datasets", "Top-100 Trending Books.csv")

# 4. Importa as bases de dados
df_reviews = pd.read_csv(caminho_reviews)
df_top100_books = pd.read_csv(caminho_books)

# 5. Elementos da Barra Lateral
books = df_top100_books["book title"].unique()
book = st.sidebar.selectbox("Books", books)
# Apenas para testar se carregou
#st.write(f"Você selecionou o livro: {book}")

df_book = df_top100_books[df_top100_books["book title"] == book]
df_reviews_f = df_reviews[df_reviews["book name"] == book]

book_title = df_book["book title"].iloc[0]
book_genre = df_book["genre"].iloc[0]
book_price = f"${df_book['book price'].iloc[0]}"
book_rating = df_book["rating"].iloc[0]
book_year = df_book["year of publication"].iloc[0]

st.title(book_title)
st.subheader(book_genre)
col1, col2, col3 = st.columns(3)
col1.metric("Price", book_price)
col2.metric("Rating", book_rating)
col3.metric("Year of Publication", book_year)

st.divider()

for row in df_reviews_f.values:
    message = st.chat_message(f"{row[4]}")
    message.write(f"**{row[2]}**")
    message.write(row[5])