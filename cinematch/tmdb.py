"""TMDB API client.

Owner: Katy (P4). Tasks P4-2, P4-3, P4-4 in the team tasks document.

STUB: every method below returns sample movies from data/sample_movies.json,
so the app works before the real client exists. Replace the body of each
function with the real implementation; keep the names and parameters.
"""

import requests  # noqa: F401  (used by the real implementation)

from cinematch.models import Movie
from cinematch.sample_data import load_sample_movies, sample_genre_names

BASE_URL = "https://api.themoviedb.org/3"
IMAGE_BASE_URL = "https://image.tmdb.org/t/p/w342"


class TmdbError(Exception):
    """Raised when TMDB answers with anything other than status 200."""


def parse_movie(raw: dict, genre_names: dict[int, str]) -> Movie:
    """Turn one TMDB movie (list item or details) into a Movie.  (P4-2)"""
    if raw.get("genres"):
        genres = [genre["name"] for genre in raw["genres"]]
    else:
        genres = [genre_names[gid] for gid in raw.get("genre_ids", []) if gid in genre_names]

    date = raw.get("release_date") or ""
    release_year = int(date[:4]) if date[:4].isdigit() else None

    # only details carry credits; list items give an empty cast
    cast_entries = (raw.get("credits") or {}).get("cast") or []

    return {
        "id": raw["id"],
        "title": raw["title"],
        "overview": raw.get("overview") or "",
        "release_year": release_year,
        "genres": genres,
        "rating": float(raw.get("vote_average") or 0),
        "poster_url": IMAGE_BASE_URL + raw["poster_path"] if raw.get("poster_path") else None,
        "cast": [person["name"] for person in cast_entries[:5]],
    }


class TmdbClient:
    def __init__(self, token: str, session=None):
        """`session` defaults to requests.Session(); tests pass a fake one."""
        self.token = token
        self.session = session or requests.Session()
        self._genres: dict[int, str] | None = None

    def _get(self, path: str, **params) -> dict:
        """The one place every TMDB request goes through.  (P4-3)"""
        params.setdefault("language", "en-US")
        headers = {"Authorization": f"Bearer {self.token}", "accept": "application/json"}
        response = self.session.get(BASE_URL + path, params=params, headers=headers, timeout=10)
        if response.status_code != 200:
            raise TmdbError(f"TMDB returned {response.status_code}")
        return response.json()

    def genres(self) -> dict[int, str]:
        """Genre id -> genre name. Asks TMDB once and keeps the result.  (P4-3)"""
        if self._genres is None:
            data = self._get("/genre/movie/list")
            self._genres = {genre["id"]: genre["name"] for genre in data["genres"]}
        return self._genres

    def trending(self, limit: int = 20) -> list[Movie]:
        """Movies trending this week.  (P4-3)"""
        data = self._get("/trending/movie/week")
        names = self.genres()
        return [parse_movie(raw, names) for raw in data["results"][:limit]]

    def popular(self, page: int = 1) -> list[Movie]:
        """Popular movies, 20 per page.  (P4-3)"""
        data = self._get("/movie/popular", page=page)
        names = self.genres()
        return [parse_movie(raw, names) for raw in data["results"]]

    def search(self, query: str, page: int = 1) -> list[Movie]:
        """Movies whose title matches `query`. Empty query: no request.  (P4-3)"""
        if not query.strip():
            return []
        data = self._get("/search/movie", query=query, page=page)
        names = self.genres()
        return [parse_movie(raw, names) for raw in data["results"]]

    def details(self, movie_id: int) -> Movie:
        """One movie with up to 5 cast names.  (P4-4)"""
        for movie in load_sample_movies():
            if movie["id"] == movie_id:
                return movie
        raise TmdbError("TMDB returned 404")

    def discover(self, genres=(), year_from=None, year_to=None,
                 min_rating=None, page: int = 1) -> list[Movie]:
        """Movies filtered by genre names, years and minimum rating.  (P4-4)"""
        result = []
        for movie in load_sample_movies():
            year = movie["release_year"] or 0
            if genres and not set(genres) & set(movie["genres"]):
                continue
            if year_from is not None and year < year_from:
                continue
            if year_to is not None and year > year_to:
                continue
            if min_rating is not None and movie["rating"] < min_rating:
                continue
            result.append(movie)
        return result
