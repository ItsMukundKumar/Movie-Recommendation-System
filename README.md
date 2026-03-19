<h1 align="center">🎬 Movie Recommendation System</h1>

<p align="center">
  A content-based movie recommender built using NLP (TF-IDF) and Cosine Similarity
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10-blue?logo=python">
  <img src="https://img.shields.io/badge/Streamlit-App-red?logo=streamlit">
  <img src="https://img.shields.io/badge/Machine%20Learning-TFIDF-green">
</p>

---

## 🚀 Features

<ul>
  <li>🔍 Search movies (case-insensitive)</li>
  <li>🎯 Top 10 similar movie recommendations</li>
  <li>📊 TF-IDF + Cosine Similarity</li>
  <li>🖥️ Interactive Streamlit UI</li>
  <li>📂 Multi-page app (Search + About)</li>
</ul>

---

## 🧠 How It Works

<ol>
  <li>Movie text data is converted into vectors using <b>TF-IDF</b></li>
  <li>Each movie becomes a numerical representation</li>
  <li><b>Cosine Similarity</b> finds similarity between movies</li>
  <li>Top 10 most similar movies are recommended</li>
</ol>

---

## 🛠️ Tech Stack

<p>
  <img src="https://skillicons.dev/icons?i=python,pandas,sklearn" />
</p>

- Python  
- Pandas  
- Scikit-learn  
- Streamlit  

---

## 📁 Project Structure

<pre>
movie-recommendation-system/
│
├── main.py
├── requirements.txt
├── README.md
│
├── df.pkl
├── tfidf_matrix.pkl
│
├── Movie_Recommendation_System.ipynb
├── movies_metadata.csv
</pre>

---

## ▶️ Run Locally

```bash
git clone https://github.com/YOUR_USERNAME/movie-recommendation-system.git
cd movie-recommendation-system
pip install -r requirements.txt
streamlit run main.py


👨‍💻 Author
<p> <b>Mukund Kumar</b><br> Machine Learning Enthusiast </p>