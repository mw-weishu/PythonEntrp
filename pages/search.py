"""Search and filters. Owner: Zoey (P3), task P3-4."""

from datetime import date

import streamlit as st

from cinematch.service import ServiceError
from ui import get_service, movie_grid, require_app

require_app()

FIRST_YEAR = 1950

service = get_service()

st.title("Search")
try:
    genre_names = service.genre_names()
except ServiceError as error:
    st.error(str(error))
    st.stop()

query = st.text_input("Movie title", placeholder="e.g. The Matrix")

with st.expander("Filters"):
    st.caption("Filters also apply to a title search.")
    this_year = date.today().year
    genres = st.multiselect("Genres", genre_names)
    year_from, year_to = st.slider("Release year", FIRST_YEAR, this_year, (FIRST_YEAR, this_year))
    min_rating = st.slider("Minimum rating", 0.0, 10.0, 0.0, step=0.5)

# Only the filters the user actually changed; None means "no limit".
chosen_from = year_from if year_from > FIRST_YEAR else None
chosen_to = year_to if year_to < this_year else None
chosen_rating = min_rating if min_rating > 0 else None


def matches_filters(movie: dict) -> bool:
    """True if a movie passes the filters, with the same rules as browse().  (P3-9)"""
    if genres and not set(genres) & set(movie["genres"]):
        return False
    year = movie["release_year"]
    if chosen_from is not None and (year is None or year < chosen_from):
        return False
    if chosen_to is not None and (year is None or year > chosen_to):
        return False
    return chosen_rating is None or movie["rating"] >= chosen_rating


try:
    if query.strip():
        # The filters apply to the title search too.  (P3-9)
        movies = [movie for movie in service.search(query) if matches_filters(movie)]
    else:
        movies = service.browse(genres=genres, year_from=chosen_from,
                                year_to=chosen_to, min_rating=chosen_rating)
except ServiceError as error:
    st.error(str(error))
    st.stop()

if movies:
    movie_grid(movies, key="search")
else:
    st.info("No movies found.")
