import streamlit as st
import pickle
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

# -------------------------------
# Load Data
# -------------------------------
df = pd.read_csv('df.pkl')
tfidf_matrix = pickle.load(open('tfidf_matrix.pkl', 'rb'))

# Create lowercase mapping (IMPORTANT)
df['title_lower'] = df['title'].str.lower().str.strip()

# -------------------------------
# Recommendation Function
# -------------------------------
def recommend(movie_name):
    movie_name = movie_name.lower().strip()

    # find match (case-insensitive)
    matches = df[df['title_lower'] == movie_name]

    if matches.empty:
        return None

    idx = matches.index[0]

    sim_scores = cosine_similarity(tfidf_matrix[idx], tfidf_matrix).flatten()
    sim_indices = sim_scores.argsort()[-11:][::-1][1:]

    movies = df['title'].iloc[sim_indices].tolist()
    scores = sim_scores[sim_indices]

    return list(zip(movies, scores))

# -------------------------------
# Streamlit UI
# -------------------------------
st.set_page_config(page_title="Movie Recommender", layout="centered")

st.title("🎬 Movie Recommendation System")
st.write("Type movie name (case doesn't matter)")

# -------------------------------
# Text Input (Primary)
# -------------------------------
user_input = st.text_input("Enter Movie Name")

if st.button("Recommend"):
    if user_input:
        results = recommend(user_input)

        if results:
            st.subheader("Top 10 Recommendations:")
            for i, (movie, score) in enumerate(results, 1):
                st.write(f"{i}. {movie}")
        else:
            st.warning("Movie not found in dataset")
    else:
        st.warning("Please enter a movie name")

# -------------------------------
# Dropdown (Optional)
# -------------------------------
st.markdown("---")
st.subheader("Or select from list")

selected_movie = st.selectbox("Select Movie", df['title'])

if st.button("Recommend from dropdown"):
    results = recommend(selected_movie)

    if results:
        st.subheader("Top 10 Recommendations:")
        for i, (movie, score) in enumerate(results, 1):
            st.write(f"{i}. {movie}")