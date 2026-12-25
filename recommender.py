import pandas as pd
import numpy as np

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# LOAD DATASET

movies = pd.read_csv("data/movies.csv")

movies.columns = movies.columns.str.strip().str.lower()

required_columns = [
    "title", "type", "genres", "overview",
    "release_year", "language", "cast",
    "director", "rating", "keywords"
]

for column in required_columns:
    if column not in movies.columns:
        movies[column] = ""

movies = movies.fillna("")
movies = movies.drop_duplicates(subset=["title"])
movies = movies.reset_index(drop=True)


# COMBINE FEATURES

movies["combined_features"] = (
    movies["title"].astype(str) + " " +
    movies["type"].astype(str) + " " +
    movies["genres"].astype(str) + " " +
    movies["overview"].astype(str) + " " +
    movies["cast"].astype(str) + " " +
    movies["director"].astype(str) + " " +
    movies["keywords"].astype(str)
)


# TF-IDF MODEL

vectorizer = TfidfVectorizer(
    stop_words="english",
    ngram_range=(1, 2),
    max_features=30000
)

feature_matrix = vectorizer.fit_transform(
    movies["combined_features"]
)

similarity_matrix = cosine_similarity(feature_matrix)


# TITLE RECOMMENDATIONS

def recommend(title, number=6):

    matches = movies[
        movies["title"].str.lower() == title.lower()
    ]

    if matches.empty:
        return pd.DataFrame()

    index = matches.index[0]

    scores = list(enumerate(similarity_matrix[index]))

    scores = sorted(
        scores,
        key=lambda x: x[1],
        reverse=True
    )

    results = []

    for movie_index, score in scores:

        if movie_index == index:
            continue

        item = movies.iloc[movie_index].copy()

        item["similarity"] = round(score * 100, 2)

        results.append(item)

        if len(results) == number:
            break

    return pd.DataFrame(results)


# MOOD RECOMMENDATIONS

mood_descriptions = {

    "Mind-Blown":
    "complex mysteries plot twists science fiction time travel psychological stories",

    "Dark":
    "dark atmosphere horror crime suspense psychological thriller",

    "Emotional":
    "emotional drama relationships family meaningful stories",

    "Adventurous":
    "adventure exploration action fantasy survival",

    "Curious":
    "science discoveries mysteries investigation documentaries",

    "Philosophical":
    "existence reality consciousness humanity universe philosophy"

}


def recommend_by_mood(mood, number=6):

    if mood not in mood_descriptions:
        return pd.DataFrame()

    query_vector = vectorizer.transform(
        [mood_descriptions[mood]]
    )

    scores = cosine_similarity(
        query_vector,
        feature_matrix
    ).flatten()

    ranked_indices = scores.argsort()[::-1]

    results = []

    for index in ranked_indices[:number]:

        item = movies.iloc[index].copy()

        item["similarity"] = round(
            scores[index] * 100, 2
        )

        results.append(item)

    return pd.DataFrame(results)


# PERSONAL TASTE RECOMMENDATIONS

def personalised_recommend(preferences, number=6):

    if preferences.empty:
        return pd.DataFrame()

    liked = preferences[
        preferences["rating"] == 1
    ]

    disliked = preferences[
        preferences["rating"] == -1
    ]

    if liked.empty:
        return pd.DataFrame()

    liked_indices = movies[
        movies["title"].isin(liked["title"])
    ].index.tolist()

    if not liked_indices:
        return pd.DataFrame()

    liked_vectors = feature_matrix[liked_indices]

    user_profile = np.asarray(
        liked_vectors.mean(axis=0)
    )

    if not disliked.empty:

        disliked_indices = movies[
            movies["title"].isin(disliked["title"])
        ].index.tolist()

        if disliked_indices:

            disliked_vectors = feature_matrix[
                disliked_indices
            ]

            disliked_profile = np.asarray(
                disliked_vectors.mean(axis=0)
            )

            user_profile = (
                user_profile - 0.5 * disliked_profile
            )

    scores = cosine_similarity(
        user_profile,
        feature_matrix
    ).flatten()

    already_rated = set(preferences["title"])

    ranked_indices = scores.argsort()[::-1]

    results = []

    for index in ranked_indices:

        title = movies.iloc[index]["title"]

        if title in already_rated:
            continue

        item = movies.iloc[index].copy()

        item["similarity"] = round(
            scores[index] * 100, 2
        )

        results.append(item)

        if len(results) == number:
            break

    return pd.DataFrame(results)


# RECOMMENDATION EXPLANATION

def explain_recommendation(title, preferences):

    selected = movies[
        movies["title"] == title
    ]

    if selected.empty:
        return "Selected based on content similarity."

    liked = preferences[
        preferences["rating"] == 1
    ]

    if liked.empty:
        return "Selected based on matching genres and content."

    selected_genres = str(
        selected.iloc[0]["genres"]
    ).lower()

    matching_genres = []

    for liked_title in liked["title"]:

        liked_movie = movies[
            movies["title"] == liked_title
        ]

        if liked_movie.empty:
            continue

        genres = str(
            liked_movie.iloc[0]["genres"]
        ).lower()

        for genre in genres.replace("|", ",").split(","):

            genre = genre.strip()

            if genre and genre in selected_genres:
                matching_genres.append(genre)

    matching_genres = list(set(matching_genres))

    if matching_genres:

        return (
            "Recommended because it shares interests "
            "with your liked titles, including "
            + ", ".join(matching_genres)
            + "."
        )

    return "Recommended based on similarities in its content."