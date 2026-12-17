"""The only module the pages call. Combines tmdb, db and recommender.

Owner: Victoria (P1). Tasks P1-3 to P1-5 in the team tasks document.

STUB: browsing goes straight to the TMDB client (which is itself a stub until
Katy's work is merged), and user data lives in memory instead of the database,
so every page works from day one. Replace the bodies; keep names and parameters.
"""

from cinematch import recommender
from cinematch.models import Movie, Profile, Recommendation
from cinematch.sample_data import sample_profile
from cinematch.tmdb import TmdbClient


class ServiceError(Exception):
    """Raised with a message the pages can show to the user."""


class CineMatch:
    def __init__(self, db_path: str, tmdb_token: str, client=None):
        """`client` defaults to TmdbClient(tmdb_token); tests pass a fake one."""
        self.db_path = db_path
        self.client = client if client is not None else TmdbClient(tmdb_token)
        self._profile = sample_profile()  # STUB: in-memory user data

    # ---- browsing (P1-3) -------------------------------------------------

    def home(self) -> dict[str, list[Movie]]:
        """{"trending": [...], "popular": [...]}"""
        return {"trending": self.client.trending(), "popular": self.client.popular()}

    def search(self, query: str) -> list[Movie]:
        return self.client.search(query)

    def browse(self, genres=(), year_from=None, year_to=None, min_rating=None) -> list[Movie]:
        return self.client.discover(genres, year_from, year_to, min_rating)

    def details(self, movie_id: int) -> Movie:
        return self.client.details(movie_id)

    def genre_names(self) -> list[str]:
        return sorted(self.client.genres().values())

    # ---- user actions (P1-4) ---------------------------------------------

    def login(self, username: str) -> int:
        self._profile["username"] = username.strip() or "demo"
        return self._profile["user_id"]

    def profile(self, user_id: int) -> Profile:
        return self._profile

    def profile_movies(self, user_id: int) -> dict[str, list[Movie]]:
        """{"liked": [...], "disliked": [...], "watchlist": [...]}"""
        return {key: [self.details(i) for i in self._profile[key]]
                for key in ("liked", "disliked", "watchlist")}

    def rate(self, user_id: int, movie_id: int, liked: bool | None) -> None:
        """liked=True likes, False dislikes, None clears the rating."""
        for key in ("liked", "disliked"):
            if movie_id in self._profile[key]:
                self._profile[key].remove(movie_id)
        if liked is True:
            self._profile["liked"].append(movie_id)
        elif liked is False:
            self._profile["disliked"].append(movie_id)

    def toggle_watchlist(self, user_id: int, movie_id: int) -> bool:
        """Returns True when the movie is on the watchlist afterwards."""
        if movie_id in self._profile["watchlist"]:
            self._profile["watchlist"].remove(movie_id)
            return False
        self._profile["watchlist"].append(movie_id)
        return True

    def set_genres(self, user_id: int, genres: list[str]) -> None:
        self._profile["favourite_genres"] = sorted(genres)

    # ---- recommendations (P1-5) ------------------------------------------

    def recommendations(self, user_id: int, limit: int = 10) -> list[Recommendation]:
        candidates = self.client.popular()
        return recommender.rank_for_profile(self._profile, [], [], candidates, {}, limit)

    def describe(self, text: str, limit: int = 10) -> list[Recommendation]:
        if not text.strip():
            return []
        candidates = self.client.popular()
        query = recommender.embed([text])[0]
        return recommender.rank_for_description(text, query, candidates, {}, limit)
