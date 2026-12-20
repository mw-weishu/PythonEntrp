"""Tests for cinematch/tmdb.py. Owner: Katy (P4).

Use the saved responses in tests/fixtures/ (never the real API).
Example of a test:

    import json
    from cinematch.tmdb import parse_movie

    def test_parse_details():
        raw = json.load(open("tests/fixtures/details_603.json", encoding="utf-8"))
        movie = parse_movie(raw, {})
        assert movie["title"] == "The Matrix"
"""

import json

from cinematch.tmdb import parse_movie


def load(name):
    with open(f"tests/fixtures/{name}", encoding="utf-8") as file:
        return json.load(file)


def genre_map():
    return {genre["id"]: genre["name"] for genre in load("genres.json")["genres"]}


def test_parse_details_the_matrix():
    movie = parse_movie(load("details_603.json"), genre_map())
    assert movie["title"] == "The Matrix"
    assert movie["release_year"] == 1999
    assert "Science Fiction" in movie["genres"]
    assert len(movie["cast"]) == 5


def test_parse_trending_item_has_genres_and_no_cast():
    item = load("trending.json")["results"][0]
    movie = parse_movie(item, genre_map())
    assert movie["genres"]
    assert all(isinstance(name, str) for name in movie["genres"])
    assert movie["cast"] == []

