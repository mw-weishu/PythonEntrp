"""SQLite storage for users, favourite genres, ratings and the watchlist.

Owner: Victoria (P1). Tasks P1-1 and P1-2 in the team tasks document.

STUB: every function raises NotImplementedError. Only service.py calls this
module, and its stub does not call it yet, so the app works without it.
"""

import sqlite3

from cinematch.models import Profile

SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id         INTEGER PRIMARY KEY,
    username   TEXT NOT NULL UNIQUE,
    created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS favourite_genres (
    user_id INTEGER NOT NULL REFERENCES users(id),
    genre   TEXT NOT NULL,
    PRIMARY KEY (user_id, genre)
);
CREATE TABLE IF NOT EXISTS ratings (
    user_id  INTEGER NOT NULL REFERENCES users(id),
    movie_id INTEGER NOT NULL,
    liked    INTEGER NOT NULL,          -- 1 = liked, 0 = disliked
    rated_at TEXT NOT NULL,
    PRIMARY KEY (user_id, movie_id)
);
CREATE TABLE IF NOT EXISTS watchlist (
    user_id  INTEGER NOT NULL REFERENCES users(id),
    movie_id INTEGER NOT NULL,
    added_at TEXT NOT NULL,
    PRIMARY KEY (user_id, movie_id)
);
"""


def connect(path: str = "data/cinematch.db") -> sqlite3.Connection:
    """Open the database and create the tables if needed.  (P1-1)"""
    raise NotImplementedError("P1-1")


def get_or_create_user(conn, username: str) -> int:
    """Return the id of `username`, creating the user if needed.  (P1-1)"""
    raise NotImplementedError("P1-1")


def get_profile(conn, user_id: int) -> Profile:
    """Everything stored about one user.  (P1-2)"""
    raise NotImplementedError("P1-2")


def set_favourite_genres(conn, user_id: int, genres: list[str]) -> None:
    """Replace the user's favourite genres.  (P1-2)"""
    raise NotImplementedError("P1-2")


def rate_movie(conn, user_id: int, movie_id: int, liked: bool) -> None:
    """Like (True) or dislike (False) a movie, replacing any earlier rating.  (P1-2)"""
    raise NotImplementedError("P1-2")


def clear_rating(conn, user_id: int, movie_id: int) -> None:
    """Remove the user's rating of a movie.  (P1-2)"""
    raise NotImplementedError("P1-2")


def add_to_watchlist(conn, user_id: int, movie_id: int) -> None:
    """Add a movie to the watchlist; adding it twice changes nothing.  (P1-2)"""
    raise NotImplementedError("P1-2")


def remove_from_watchlist(conn, user_id: int, movie_id: int) -> None:
    """Remove a movie from the watchlist.  (P1-2)"""
    raise NotImplementedError("P1-2")
