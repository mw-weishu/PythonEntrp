"""Home page: trending and popular movies. Owner: Zoey (P3), task P3-3."""

import streamlit as st

from cinematch.service import ServiceError
from ui import get_service, movie_grid, require_app

require_app()

st.title("CineMatch")
st.write("Find your next movie: browse what is popular, search, or ask for recommendations.")

try:
    data = get_service().home()
except ServiceError as error:
    st.error(str(error))
    st.stop()

st.subheader("Trending this week")
movie_grid(data["trending"], key="trending")
st.subheader("Popular")
movie_grid(data["popular"], key="popular")
