"""Data contract: the three shapes that cross module boundaries.

Owner: Maciej (P2). Change only through a pull request agreed in Telegram.
"""

from typing import TypedDict


class Movie(TypedDict):
    id: int                  # TMDB movie id
    title: str
    overview: str            # "" when TMDB has none
    release_year: int | None
    genres: list[str]        # names, e.g. ["Comedy", "Science Fiction"]
    rating: float            # TMDB vote_average, 0-10
    poster_url: str | None   # full URL, w342 size, or None
    cast: list[str]          # up to 5 actor names; [] except on details


class Profile(TypedDict):
    user_id: int
    username: str
    favourite_genres: list[str]
    liked: list[int]         # movie ids
    disliked: list[int]
    watchlist: list[int]


class Recommendation(TypedDict):
    movie: Movie
    score: float             # higher is better
    reason: str              # one short sentence shown under the poster
