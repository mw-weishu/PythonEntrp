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
st.session_state["app_started"] = True  # pages check this, see ui.require_app()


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

# The page goes into this box, and the footer is drawn below it *before* the page
# runs. So the footer stays even when a page ends early with st.stop().  (P3-9)
page_area = st.container()

# Footer on every page. TMDB requires its logo and this sentence (official logo:
# themoviedb.org/about/logos-attribution); the logo stays small, less prominent than ours.
TMDB_LOGO = ("https://www.themoviedb.org/assets/v4/logos/v2/"
             "blue_short-8e7b30f73a4020692ccca9c88bafe5dcb6f8a62a4c6bc55cd9ba82bb2cd95f6c.svg")
st.divider()
st.markdown(
    f'<a href="https://www.themoviedb.org" target="_blank">'
    f'<img src="{TMDB_LOGO}" alt="TMDB" height="12" style="vertical-align: middle;"></a>'
    "&nbsp;&nbsp;<small>This product uses the TMDB API but is not endorsed or certified by TMDB.</small>",
    unsafe_allow_html=True,
)

with page_area:
    navigation.run()
