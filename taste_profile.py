import sqlite3
import pandas as pd
import numpy as np

from sklearn.metrics.pairwise import cosine_similarity

from semantic_search import movies, movie_embeddings


# Create database

def initialize_database():

    connection = sqlite3.connect("user_data.db")

    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS preferences (
        title TEXT PRIMARY KEY,
        rating INTEGER
    )
    """)

    connection.commit()
    connection.close()


# Save user preference

def save_preference(title, rating):

    connection = sqlite3.connect("user_data.db")

    cursor = connection.cursor()

    cursor.execute(
        "INSERT OR REPLACE INTO preferences VALUES (?, ?)",
        (title, rating)
    )

    connection.commit()
    connection.close()


# Get user preferences

def get_preferences():

    connection = sqlite3.connect("user_data.db")

    preferences = pd.read_sql_query(
        "SELECT * FROM preferences",
        connection
    )

    connection.close()

    return preferences


# Generate personalised recommendations

def personalised_recommend(number=6):

    preferences = get_preferences()

    liked = preferences[preferences["rating"] == 1]
    disliked = preferences[preferences["rating"] == -1]

    if liked.empty:

        return pd.DataFrame()

    liked_indices = movies[
        movies["title"].isin(liked["title"])
    ].index.tolist()

    liked_vectors = movie_embeddings[liked_indices]

    user_profile = np.mean(liked_vectors, axis=0)

    if not disliked.empty:

        disliked_indices = movies[
            movies["title"].isin(disliked["title"])
        ].index.tolist()

        if disliked_indices:

            disliked_vectors = movie_embeddings[disliked_indices]

            user_profile = (
                user_profile -
                0.5 * np.mean(disliked_vectors, axis=0)
            )

    scores = cosine_similarity(
        [user_profile],
        movie_embeddings
    ).flatten()

    already_rated = set(preferences["title"])

    ranked_indices = scores.argsort()[::-1]

    recommendations = []

    for index in ranked_indices:

        title = movies.iloc[index]["title"]

        if title in already_rated:
            continue

        item = movies.iloc[index].copy()

        item["similarity"] = round(
            scores[index] * 100, 2
        )

        recommendations.append(item)

        if len(recommendations) == number:
            break

    return pd.DataFrame(recommendations)


initialize_database()