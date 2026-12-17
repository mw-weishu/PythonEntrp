"""Tests for cinematch/recommender.py. Owner: Maciej (P2).

No model in tests: ranking functions get small hand-made vectors.
"""

from cinematch.recommender import movie_text


def test_movie_text():
    movie = {"id": 1, "title": "Up", "overview": "A house flies.", "release_year": 2009,
             "genres": ["Animation", "Adventure"], "rating": 7.9, "poster_url": None, "cast": []}
    assert movie_text(movie) == "Up. Animation, Adventure. A house flies."
