"""A fake TMDB client for service tests: same methods, no network.

Owner: Maciej (P2).
"""

from cinematch.models import Movie
from cinematch.sample_data import load_sample_movies, sample_genre_names
from cinematch.tmdb import TmdbError


class FakeTmdbClient:
    def __init__(self, fail: bool = False):
        """fail=True makes every method raise TmdbError, to test error handling."""
        self.fail = fail
        self.movies = load_sample_movies()

    def _check(self):
        if self.fail:
            raise TmdbError("TMDB returned 500")

    def genres(self) -> dict[int, str]:
        self._check()
        return {index: name for index, name in enumerate(sample_genre_names(), start=1)}

    def trending(self, limit: int = 20) -> list[Movie]:
        self._check()
        return self.movies[:limit]

    def popular(self, page: int = 1) -> list[Movie]:
        self._check()
        return self.movies

    def search(self, query: str, page: int = 1) -> list[Movie]:
        self._check()
        return [m for m in self.movies if query.lower() in m["title"].lower()]

    def details(self, movie_id: int) -> Movie:
        self._check()
        for movie in self.movies:
            if movie["id"] == movie_id:
                return movie
        raise TmdbError("TMDB returned 404")

    def discover(self, genres=(), year_from=None, year_to=None,
                 min_rating=None, page: int = 1) -> list[Movie]:
        self._check()
        return [m for m in self.movies if not genres or set(genres) & set(m["genres"])]
