"""Recommendations: "For you" and "Describe what you want". Owner: Zoey (P3), task P3-7."""

import streamlit as st

from cinematch.service import ServiceError
from ui import current_user_id, get_service, login_hint, recommendation_grid, require_app

require_app()

service = get_service()
user_id = current_user_id()

st.title("Recommendations")
for_you, describe = st.tabs(["For you", "Describe what you want"])

with for_you:
    if user_id is None:
        login_hint("Log in to get personal recommendations.")
    else:
        try:
            profile = service.profile(user_id)
            if not profile["liked"] and not profile["favourite_genres"]:
                st.info("Like a few movies or pick favourite genres to get better suggestions.")
            with st.spinner("Finding movies for you…"):
                recs = service.recommendations(user_id)
        except ServiceError as error:
            st.error(str(error))
        else:
            recommendation_grid(recs, key="for-you")

with describe:
    text = st.text_area("Describe a movie", placeholder="a light sci-fi comedy from the 90s")
    if st.button("Find movies"):
        if not text.strip():
            st.warning("Write a few words about the movie first.")
        else:
            try:
                with st.spinner("Finding movies for you…"):
                    # Kept in the session so the cards (and their Details buttons)
                    # are still there when the page runs again after a click.
                    st.session_state["describe_results"] = service.describe(text)
                    st.session_state["describe_text"] = text
            except ServiceError as error:
                st.error(str(error))
    results = st.session_state.get("describe_results")
    if results is not None and st.session_state.get("describe_text") != text:
        # The text changed since the last search: don't show cards for the old text.  (P3-9)
        st.info("You changed the description. Press **Find movies** to search again.")
    elif results:
        recommendation_grid(results, key="describe")
    elif results == []:
        st.info("No movies found. Try describing it in other words.")
