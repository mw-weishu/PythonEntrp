"""Home page: trending and popular movies. Owner: Zoey (P3), task P3-3."""

import streamlit as st

from ui import get_service, movie_grid

data = get_service().home()

st.title("CineMatch")
st.subheader("Trending this week")
movie_grid(data["trending"], key="trending")
st.subheader("Popular")
movie_grid(data["popular"], key="popular")
