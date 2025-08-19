import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

# Synthetic data for books (title, genre)
books_data = {
    'title': ['The Lord of the Rings', 'Pride and Prejudice', 'The Hitchhiker\'s Guide to the Galaxy', 'To Kill a Mockingbird', '1984', 'Jane Eyre', 'Dune', 'The Catcher in the Rye'],
    'genre': ['Fantasy', 'Romance', 'Science Fiction', 'Fiction', 'Science Fiction', 'Romance', 'Science Fiction', 'Fiction']
}
books_df = pd.DataFrame(books_data)

# Synthetic user ratings (user_id, title, rating)
ratings_data = {
    'user_id': [1, 1, 1, 2, 2, 2, 3, 3, 3],
    'title': ['The Lord of the Rings', 'Pride and Prejudice', '1984', 'Pride and Prejudice', 'The Hitchhiker\'s Guide to the Galaxy', 'Jane Eyre', 'Dune', 'The Catcher in the Rye', '1984'],
    'rating': [5, 4, 3, 5, 4, 3, 5, 2, 4]
}
ratings_df = pd.DataFrame(ratings_data)

def get_user_profile(ratings_df, books_df, user_id):
    """
    Generates a user profile based on their ratings and book genres.
    """
    user_ratings = ratings_df[ratings_df['user_id'] == user_id]
    merged_df = pd.merge(user_ratings, books_df, on='title')
    genre_ratings = merged_df.groupby('genre')['rating'].mean()
    return genre_ratings

def recommend_books(user_profile, books_df, ratings_df, top_n=3):
    """
    Recommends books based on user profile and book genres, excluding already rated books.
    """
    genre_scores = {}
    for index, row in books_df.iterrows():
        genre = row['genre']
        title = row['title']
        if genre in user_profile.index:
            genre_scores[title] = user_profile[genre]
        else:
            genre_scores[title] = 0  # Assign a default score if genre not in profile

    # Exclude already rated books
    rated_books = ratings_df[ratings_df['user_id'] == 1]['title'].tolist() # Hardcoded user_id = 1 for demonstration
    recommendations = sorted([(title, score) for title, score in genre_scores.items() if title not in rated_books], key=lambda x: x[1], reverse=True)[:top_n]
    return recommendations

# Example usage:
user_id = 1
user_profile = get_user_profile(ratings_df, books_df, user_id)
recommendations = recommend_books(user_profile, books_df, ratings_df, top_n=2)

print(f"User Profile (User {user_id} Preference for each Genre):\n{user_profile}")
print(f"\nRecommended Books for User {user_id}:\n{recommendations}")