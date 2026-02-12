import streamlit as st
import pandas as pd
from utils.data_loader import load_data
from utils.recommender import recommend_movies

st.set_page_config(page_title="Movie Recommender", layout="centered")

st.title("🎬 Movie Recommendation System")

movie_user_matrix, movie_similarity = load_data()

movie_similarity_df = pd.DataFrame(
    movie_similarity,
    index=movie_user_matrix.index,
    columns=movie_user_matrix.index
)

movie_list = movie_user_matrix.index.tolist()

selected_movie = st.selectbox("Select a movie you like:", movie_list)
num_recommendations = st.slider("Number of Recommendations", 1, 10, 5)

if st.button("Recommend"):
    recommendations = recommend_movies(
        selected_movie,
        movie_similarity_df,
        num_recommendations
    )

    st.subheader("You may also like:")
    for i, movie in enumerate(recommendations, 1):
        st.write(f"{i}. {movie}")
