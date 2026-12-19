"""CineMatch entry point: run with `streamlit run app.py`.

Owner: Zoey (P3). Task P3-1: navigation, sidebar login and footer.
"""

import streamlit as st

from ui import get_service

st.set_page_config(page_title="CineMatch", page_icon="🎬", layout="wide")

pages = [
    st.Page("pages/home.py", title="Home", icon="🏠", default=True),
    st.Page("pages/search.py", title="Search", icon="🔎"),
    st.Page("pages/details.py", title="Movie details", icon="🎞️"),
    st.Page("pages/profile.py", title="Profile", icon="👤"),
    st.Page("pages/recommendations.py", title="Recommendations", icon="✨"),
]
navigation = st.navigation(pages)


def log_in() -> None:
    """Called by the Log in button: the id and the name go into the session."""
    name = st.session_state["login_name"].strip()
    if not name:
        st.session_state["login_error"] = "Please enter a username."
        return
    st.session_state["user_id"] = get_service().login(name)
    st.session_state["username"] = name
    st.session_state.pop("login_error", None)


def log_out() -> None:
    """Called by the Log out button."""
    st.session_state.pop("user_id", None)
    st.session_state.pop("username", None)


with st.sidebar:
    st.header("Account")
    if "user_id" in st.session_state:
        st.write(f"Logged in as **{st.session_state['username']}**")
        st.button("Log out", on_click=log_out)
    else:
        with st.form("login"):
            st.text_input("Username", key="login_name")
            st.form_submit_button("Log in", on_click=log_in)
        if "login_error" in st.session_state:
            st.warning(st.session_state["login_error"])

navigation.run()

st.divider()
st.caption("This product uses the TMDB API but is not endorsed or certified by TMDB.")
