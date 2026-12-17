"""Profile: favourite genres, liked, disliked, watchlist. Owner: Zoey (P3), task P3-5."""

import streamlit as st

from ui import current_user_id, get_service

service = get_service()
user_id = current_user_id()

st.title("Profile")
st.write(service.profile(user_id))
st.write(service.profile_movies(user_id))
