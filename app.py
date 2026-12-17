"""CineMatch entry point: run with `streamlit run app.py`.

Owner: Zoey (P3). Task P3-1 adds the sidebar login here.
"""

import streamlit as st

st.set_page_config(page_title="CineMatch", page_icon="🎬", layout="wide")

pages = [
    st.Page("pages/home.py", title="Home", icon="🏠", default=True),
    st.Page("pages/search.py", title="Search", icon="🔎"),
    st.Page("pages/details.py", title="Movie details", icon="🎞️"),
    st.Page("pages/profile.py", title="Profile", icon="👤"),
    st.Page("pages/recommendations.py", title="Recommendations", icon="✨"),
]

st.navigation(pages).run()

st.divider()
st.caption("This product uses the TMDB API but is not endorsed or certified by TMDB.")
