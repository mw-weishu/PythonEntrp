"""Shared helpers for the pages.

Owner: Zoey (P3). Tasks P3-1 and P3-2 in the team tasks document.
"""

import html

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


def current_user_id() -> int | None:
    """The logged-in user's id, or None when nobody is logged in (login is in app.py)."""
    return st.session_state.get("user_id")


def require_app() -> None:
    """Go to app.py if a page was opened by its own address (e.g. after a refresh).

    Then Streamlit runs the page file alone, without the menu, login and footer
    from app.py. Called first on every page.  (P3-9)
    """
    if "app_started" not in st.session_state:
        st.switch_page("app.py")


def login_hint(message: str) -> None:
    """A message for logged-out users that also says where the login form is.  (P3-9)"""
    st.info(f"{message}  \nUse the **Account** form in the sidebar. "
            "On a phone, tap **»** at the top left to open it.")


def poster(movie: Movie) -> None:
    """The poster, or a grey box with the title when there is no poster."""
    if movie["poster_url"]:
        st.image(movie["poster_url"], width="stretch")
    else:
        title = html.escape(movie["title"])
        st.markdown(
            '<div style="aspect-ratio: 2 / 3; background: #30363d; color: #e6edf3; '
            "display: flex; align-items: center; justify-content: center; "
            f'text-align: center; padding: 1rem; border-radius: 0.5rem;">{title}</div>',
            unsafe_allow_html=True,
        )


def open_details(movie_id: int) -> None:
    """Remember the movie and go to the details page."""
    st.session_state["movie_id"] = movie_id
    st.switch_page("pages/details.py")


def movie_card(movie: Movie, key: str, reason: str | None = None) -> None:
    """One movie: poster, title, year, rating, two genres, reason, Details button.  (P3-2)"""
    with st.container(border=True):
        poster(movie)
        st.markdown(f"**{movie['title']}**")
        year = movie["release_year"] or "—"
        lines = [f"{year} · ★ {movie['rating']:.1f}"]
        if movie["genres"]:
            lines.append(", ".join(movie["genres"][:2]))
        if reason:
            lines.append(f"_{reason}_")
        st.caption("  \n".join(lines))  # "  \n" is a line break in Markdown
        if st.button("Details", key=f"{key}-details", width="stretch"):
            open_details(movie["id"])
        # Like straight from the card, so users don't have to open every movie.  (P3-9)
        user_id = current_user_id()
        if user_id is not None:
            service = get_service()
            liked = movie["id"] in service.profile(user_id)["liked"]
            st.button("❤️ Liked" if liked else "🤍 Like", key=f"{key}-like",
                      width="stretch", disabled=liked,
                      on_click=service.rate, args=(user_id, movie["id"], True))


def movie_grid(movies: list[Movie], key: str, columns: int = 5) -> None:
    """Movies as a grid of cards with a Details button.  (P3-2)"""
    for start in range(0, len(movies), columns):
        row = st.columns(columns)
        for offset, movie in enumerate(movies[start:start + columns]):
            with row[offset]:
                movie_card(movie, key=f"{key}-{start + offset}-{movie['id']}")


def recommendation_grid(recs: list[Recommendation], key: str, columns: int = 5) -> None:
    """Recommendations as cards, with the reason under each.  (P3-2)"""
    for start in range(0, len(recs), columns):
        row = st.columns(columns)
        for offset, rec in enumerate(recs[start:start + columns]):
            with row[offset]:
                movie = rec["movie"]
                movie_card(movie, key=f"{key}-{start + offset}-{movie['id']}",
                           reason=rec["reason"])
