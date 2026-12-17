"""Shared helpers for the pages.

Owner: Zoey (P3). Tasks P3-1 and P3-2 in the team tasks document.

STUB: the grids only print the data. Replace them with real movie cards.
"""

import streamlit as st

from cinematch.models import Movie, Recommendation
from cinematch.service import CineMatch


@st.cache_resource
def get_service() -> CineMatch:
    """One service for the whole app, created once. Pages get it from here."""
    try:
        token = st.secrets["TMDB_TOKEN"]
    except Exception:
        token = ""  # the stubs need no token
    return CineMatch("data/cinematch.db", token)


def current_user_id() -> int:
    """The logged-in user's id. STUB: 1 until the login in app.py exists."""
    return st.session_state.get("user_id", 1)


def movie_grid(movies: list[Movie], key: str, columns: int = 5) -> None:
    """Movies as a grid of cards with a Details button.  (P3-2)"""
    st.write(movies)


def recommendation_grid(recs: list[Recommendation], key: str, columns: int = 5) -> None:
    """Recommendations as cards, with the reason under each.  (P3-2)"""
    st.write(recs)
