"""Movie details with like, dislike and watchlist. Owner: Zoey (P3), task P3-4."""

import streamlit as st

from ui import get_service

movie_id = st.session_state.get("movie_id", 603)  # STUB: The Matrix until Details buttons exist

st.title("Movie details")
st.write(get_service().details(movie_id))
