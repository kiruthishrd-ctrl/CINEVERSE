from sentence_transformers import SentenceTransformer

from sklearn.metrics.pairwise import cosine_similarity

from functools import lru_cache

from recommender import movies


# LOAD PRETRAINED MODEL

@lru_cache(maxsize=1)
def load_model():

    return SentenceTransformer(
        "all-MiniLM-L6-v2"
    )


# GENERATE MOVIE EMBEDDINGS

@lru_cache(maxsize=1)
def get_movie_embeddings():

    model = load_model()

    descriptions = movies[
        "combined_features"
    ].tolist()

    embeddings = model.encode(
        descriptions,
        show_progress_bar=True
    )

    return embeddings


# SEMANTIC SEARCH

def semantic_recommend(query, number=6):

    model = load_model()

    movie_embeddings = get_movie_embeddings()

    query_embedding = model.encode([query])

    scores = cosine_similarity(
        query_embedding,
        movie_embeddings
    ).flatten()

    ranked_indices = scores.argsort()[::-1]

    results = []

    for index in ranked_indices[:number]:

        item = movies.iloc[index].copy()

        item["similarity"] = round(
            scores[index] * 100, 2
        )

        results.append(item)

    import pandas as pd

    return pd.DataFrame(results)