"""Movie details with like, dislike and watchlist. Owner: Zoey (P3), task P3-5."""

import streamlit as st

from cinematch.service import ServiceError
from ui import current_user_id, get_service, login_hint, poster, require_app

require_app()

service = get_service()
user_id = current_user_id()
movie_id = st.session_state.get("movie_id")

if movie_id is None:
    st.title("Movie details")
    st.info("Choose a movie first.")
    # Give a way forward instead of a dead end.  (P3-9)
    st.page_link("pages/home.py", label="Browse movies on Home", icon="🏠")
    st.page_link("pages/search.py", label="Search for a movie", icon="🔎")
    st.stop()

try:
    movie = service.details(movie_id)
except ServiceError as error:
    st.error(str(error))
    st.stop()

left, right = st.columns([1, 2], gap="large")

with left:
    poster(movie)

with right:
    st.title(movie["title"])
    year = movie["release_year"] or "Unknown year"
    st.write(f"{year} · ★ {movie['rating']:.1f}")
    if movie["genres"]:
        st.write(" · ".join(movie["genres"]))
    st.subheader("Overview")
    st.write(movie["overview"] or "No overview available.")
    if movie["cast"]:
        st.subheader("Cast")
        st.write(", ".join(movie["cast"]))

    st.divider()
    if user_id is None:
        login_hint("Log in to rate movies and use your watchlist.")
    else:
        profile = service.profile(user_id)
        liked = movie_id in profile["liked"]
        disliked = movie_id in profile["disliked"]
        on_watchlist = movie_id in profile["watchlist"]

        if liked:
            st.success("You liked this movie.")
        elif disliked:
            st.warning("You disliked this movie.")
        else:
            st.write("You have not rated this movie yet.")

        # on_click runs before the page is drawn again, so the new state shows at once.
        like, dislike, clear = st.columns(3)
        like.button("👍 Like", disabled=liked, width="stretch",
                    on_click=service.rate, args=(user_id, movie_id, True))
        dislike.button("👎 Dislike", disabled=disliked, width="stretch",
                       on_click=service.rate, args=(user_id, movie_id, False))
        clear.button("Clear rating", disabled=not (liked or disliked), width="stretch",
                     on_click=service.rate, args=(user_id, movie_id, None))

        if on_watchlist:
            st.write("📌 This movie is on your watchlist.")
        st.button("Remove from watchlist" if on_watchlist else "Add to watchlist",
                  on_click=service.toggle_watchlist, args=(user_id, movie_id))
