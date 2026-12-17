"""Search and filters. Owner: Zoey (P3), task P3-3."""

import streamlit as st

from ui import get_service, movie_grid

service = get_service()

st.title("Search")
query = st.text_input("Movie title")
if query:
    movie_grid(service.search(query), key="search")
else:
    movie_grid(service.browse(), key="browse")
