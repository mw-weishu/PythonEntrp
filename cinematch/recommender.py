"""Embeddings, description parsing and ranking with a short reason.

Owner: Maciej (P2). Tasks P2-4 to P2-7 in the team tasks document.

STUB: embed() returns fixed vectors and the ranking functions keep the
candidates in their original order, so the app works without the model.
"""

import numpy as np

from cinematch.models import Movie, Profile, Recommendation

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


def movie_text(movie: Movie) -> str:
    """The text that gets embedded for a movie.  (P2-4)"""
    return f"{movie['title']}. {', '.join(movie['genres'])}. {movie['overview']}"


def embed(texts: list[str]) -> np.ndarray:
    """One normalised vector per text.  (P2-4)"""
    return np.full((len(texts), 4), 0.5, dtype=np.float32)


def parse_description(text: str, genre_names: list[str]) -> dict:
    """Genres and years mentioned in a description.  (P2-5)

    Returns {"genres": list[str], "year_from": int | None, "year_to": int | None}.
    """
    return {"genres": [], "year_from": None, "year_to": None}


def rank_for_profile(profile: Profile, liked: list[Movie], disliked: list[Movie],
                     candidates: list[Movie], vectors: dict[int, np.ndarray],
                     limit: int = 10) -> list[Recommendation]:
    """Personal recommendations with a reason.  (P2-6)"""
    return [{"movie": m, "score": 0.0, "reason": "Sample recommendation."}
            for m in candidates[:limit]]


def rank_for_description(text: str, query: np.ndarray, candidates: list[Movie],
                         vectors: dict[int, np.ndarray], limit: int = 10) -> list[Recommendation]:
    """Movies closest to a description.  (P2-7)"""
    return [{"movie": m, "score": 0.0, "reason": "Sample recommendation."}
            for m in candidates[:limit]]
