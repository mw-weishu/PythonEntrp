"""Profile: favourite genres, liked, disliked, watchlist. Owner: Zoey (P3), task P3-6."""

import streamlit as st

from cinematch.service import ServiceError
from ui import current_user_id, get_service, login_hint, movie_grid, require_app

require_app()

service = get_service()
user_id = current_user_id()

st.title("Profile")
if user_id is None:
    login_hint("Log in to see your profile.")
    st.stop()

try:
    profile = service.profile(user_id)
    genre_names = service.genre_names()
    movies = service.profile_movies(user_id)
except ServiceError as error:
    st.error(str(error))
    st.stop()

st.write(f"Hello, **{profile['username']}**!")

st.subheader("Favourite genres")
with st.form("favourite-genres"):
    # The default must only contain genres that are in the list of options.
    saved = [genre for genre in profile["favourite_genres"] if genre in genre_names]
    chosen = st.multiselect("Pick the genres you like", genre_names, default=saved)
    if st.form_submit_button("Save"):
        service.set_genres(user_id, chosen)
        st.success("Favourite genres saved.")

sections = [
    ("Liked", "liked", "You have not liked any movies yet."),
    ("Disliked", "disliked", "You have not disliked any movies yet."),
    ("Watchlist", "watchlist", "Your watchlist is empty. Add movies from their details page."),
]
for title, key, empty_text in sections:
    st.subheader(title)
    if movies[key]:
        movie_grid(movies[key], key=f"profile-{key}")
    else:
        st.caption(empty_text)
