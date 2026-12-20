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
    st.caption("Filters are used when the search box is empty.")
    this_year = date.today().year
    genres = st.multiselect("Genres", genre_names)
    year_from, year_to = st.slider("Release year", FIRST_YEAR, this_year, (FIRST_YEAR, this_year))
    min_rating = st.slider("Minimum rating", 0.0, 10.0, 0.0, step=0.5)

try:
    if query.strip():
        movies = service.search(query)
    else:
        # Send only the filters the user actually changed.
        movies = service.browse(
            genres=genres,
            year_from=year_from if year_from > FIRST_YEAR else None,
            year_to=year_to if year_to < this_year else None,
            min_rating=min_rating if min_rating > 0 else None,
        )
except ServiceError as error:
    st.error(str(error))
    st.stop()

if movies:
    movie_grid(movies, key="search")
else:
    st.info("No movies found.")
