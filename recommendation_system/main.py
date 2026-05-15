import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

# Load datasets
movies = pd.read_csv("movies.csv")
ratings = pd.read_csv("ratings.csv")

# Merge data
data = pd.merge(ratings, movies, on='movieId')

# Movie-user matrix (IMPORTANT FIX)
movie_user_matrix = data.pivot_table(index='movieId', columns='userId', values='rating').fillna(0)

# Similarity (movie-based)
similarity = cosine_similarity(movie_user_matrix)

print("🎬 Recommendation System Ready!")

# Get movie ID from title
def get_movie_id(title):
    result = movies[movies['title'].str.contains(title, case=False, na=False)]
    if result.empty:
        return None
    return result.iloc[0]['movieId']

# Recommendation function
def recommend(movie_title):
    movie_id = get_movie_id(movie_title)

    if movie_id is None:
        return "❌ Movie not found. Try another movie name!"

    movie_idx = movie_user_matrix.index.get_loc(movie_id)

    scores = list(enumerate(similarity[movie_idx]))
    sorted_scores = sorted(scores, key=lambda x: x[1], reverse=True)[1:6]

    recommendations = []
    for i in sorted_scores:
        movie_id_rec = movie_user_matrix.index[i[0]]
        title = movies[movies['movieId'] == movie_id_rec]['title'].values[0]
        recommendations.append(title)

    return recommendations

# 🔥 USER INPUT LOOP
while True:
    user_input = input("\n🎬 Enter movie name (or type exit): ")

    if user_input.lower() == "exit":
        print("👋 Goodbye!")
        break

    print("\n✨ Top Recommendations:")
    print(recommend(user_input))