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
        self.last_params = params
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


def details_session():
    return FakeSession({
        "/genre/movie/list": load("genres.json"),
        "/movie/603": load("details_603.json"),
        "/discover/movie": load("discover.json"),
        "/movie/603/recommendations": load("recommendations_603.json"),
    })


def test_details_the_matrix_has_five_cast_names():
    client = TmdbClient("token", session=details_session())
    movie = client.details(603)
    assert movie["title"] == "The Matrix"
    assert len(movie["cast"]) == 5


def test_discover_sends_the_exact_parameters():
    session = details_session()
    client = TmdbClient("token", session=session)
    client.discover(["Comedy"], 1990, 1999, 6.5)
    assert session.last_params == {
        "language": "en-US",
        "page": 1,
        "with_genres": "35",
        "primary_release_date.gte": "1990-01-01",
        "primary_release_date.lte": "1999-12-31",
        "vote_average.gte": 6.5,
        "vote_count.gte": 50,
        "sort_by": "popularity.desc",
    }


def test_discover_returns_movies():
    client = TmdbClient("token", session=details_session())
    movies = client.discover(["Comedy"], 1990, 1999, 6.5)
    assert movies


def test_recommendations_for_returns_movies():
    client = TmdbClient("token", session=details_session())
    movies = client.recommendations_for(603)
    assert movies
    assert all("title" in movie for movie in movies)

