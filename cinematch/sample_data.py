"""Sample movies used by the stubs and the tests (no network needed).

Owner: Maciej (P2).
"""

import json
from pathlib import Path

from cinematch.models import Movie, Profile

SAMPLE_FILE = Path(__file__).resolve().parent.parent / "data" / "sample_movies.json"


def load_sample_movies() -> list[Movie]:
    """Return the movies from data/sample_movies.json."""
    with open(SAMPLE_FILE, encoding="utf-8") as file:
        return json.load(file)


def sample_genre_names() -> list[str]:
    """Return every genre that appears in the sample movies, sorted."""
    return sorted({genre for movie in load_sample_movies() for genre in movie["genres"]})


def sample_profile(user_id: int = 1, username: str = "demo") -> Profile:
    """Return a fixed profile that fits the sample movies."""
    return {
        "user_id": user_id,
        "username": username,
        "favourite_genres": ["Science Fiction"],
        "liked": [603],
        "disliked": [694],
        "watchlist": [27205],
    }
