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


from cinematch.tmdb import TmdbClient, TmdbError


class FakeResponse:
    def __init__(self, data, status_code=200):
        self._data, self.status_code = data, status_code

    def json(self):
        return self._data


class FakeSession:
    def __init__(self, responses, status_code=200):
        self.responses, self.calls, self.status_code = responses, [], status_code

    def get(self, url, params=None, headers=None, timeout=None):
        self.calls.append(url)
        path = url.split("/3", 1)[1]
        if self.status_code != 200:
            return FakeResponse({}, self.status_code)
        return FakeResponse(self.responses[path])


def fixture_session():
    return FakeSession({
        "/genre/movie/list": load("genres.json"),
        "/trending/movie/week": load("trending.json"),
        "/movie/popular": load("popular.json"),
        "/search/movie": load("search_matrix.json"),
    })


def test_genres_maps_ids_to_names():
    client = TmdbClient("token", session=fixture_session())
    names = client.genres()
    assert names[35] == "Comedy"


def test_genres_asks_tmdb_only_once():
    session = fixture_session()
    client = TmdbClient("token", session=session)
    client.genres()
    client.genres()
    assert session.calls.count("https://api.themoviedb.org/3/genre/movie/list") == 1


def test_trending_returns_movies_with_genre_names():
    client = TmdbClient("token", session=fixture_session())
    movies = client.trending(limit=20)
    assert 0 < len(movies) <= 20
    assert movies[0]["title"]
    assert movies[0]["genres"]


def test_popular_returns_movies():
    client = TmdbClient("token", session=fixture_session())
    movies = client.popular()
    assert movies
    assert all("title" in movie for movie in movies)


def test_search_finds_the_matrix():
    client = TmdbClient("token", session=fixture_session())
    ids = [movie["id"] for movie in client.search("matrix")]
    assert 603 in ids


def test_empty_search_makes_no_request():
    session = fixture_session()
    client = TmdbClient("token", session=session)
    assert client.search("") == []
    assert session.calls == []


def test_401_raises_tmdb_error():
    client = TmdbClient("token", session=FakeSession({}, status_code=401))
    try:
        client.popular()
    except TmdbError as error:
        assert str(error) == "TMDB returned 401"
    else:
        raise AssertionError("expected TmdbError")

