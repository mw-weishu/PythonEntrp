"""Recommendations: "For you" and "Describe what you want". Owner: Zoey (P3), task P3-6."""

import streamlit as st

from ui import current_user_id, get_service, recommendation_grid

service = get_service()

st.title("Recommendations")
for_you, describe = st.tabs(["For you", "Describe what you want"])

with for_you:
    recommendation_grid(service.recommendations(current_user_id()), key="for-you")

with describe:
    text = st.text_area("Describe a movie", placeholder="a light sci-fi comedy from the 90s")
    if st.button("Find movies"):
        recommendation_grid(service.describe(text), key="describe")
