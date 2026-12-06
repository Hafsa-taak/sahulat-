"""SAHULAT entry point: page config, CSS, session state, navigation, routing."""
import streamlit as st

from utils.helpers import BASE_DIR, go_to

_favicon = BASE_DIR / "assets" / "favicon.png"
st.set_page_config(page_title="SAHULAT", page_icon=str(_favicon) if _favicon.exists() else "🏠", layout="wide")

from modules import auth, booking, dashboard, landing, profile, services  # noqa: E402
from modules.booking import BookingManager  # noqa: E402
from utils.storage import DataManager  # noqa: E402
from utils.styling import inject_css  # noqa: E402

PROTECTED = ["Dashboard", "New Booking", "My Bookings", "Profile"]
LOGGED_IN_NAV = ["Dashboard", "Services", "New Booking", "My Bookings", "Profile"]


def init_state():
    st.session_state.setdefault("page", "Home")
    st.session_state.setdefault("user_id", None)


def top_nav():
    cols = st.columns([3, 1, 1, 1, 1, 1])
    cols[0].markdown('<div class="sh-brand">SAHULAT</div>', unsafe_allow_html=True)
    for col, name in zip(cols[1:], ["Home", "Services", "About", "Login", "Signup"]):
        col.button(name, key=f"nav_{name}", on_click=go_to, args=(name,))


def sidebar_nav(user, manager):
    with st.sidebar:
        st.markdown("## SAHULAT")
        st.write(f"Signed in as {user.full_name}")
        for name in LOGGED_IN_NAV:
            st.button(name, key=f"side_{name}", on_click=go_to, args=(name,))
        st.button("Logout", key="side_logout", on_click=auth.logout)
        st.divider()
        if st.checkbox("Demo mode", help="Shows presentation-only actions"):
            if st.button("Mark oldest Pending as Completed"):
                ok, msg = manager.complete_oldest_pending(user.user_id)
                st.session_state["flash"] = msg
                st.rerun()


def main():
    inject_css()
    init_state()
    dm = DataManager()
    dm.ensure_files_exist()
    manager = BookingManager(dm)
    user = auth.get_current_user(dm)
    warn_box = st.container()
    page = st.session_state["page"]

    if user:
        sidebar_nav(user, manager)
        if page in ("Home", "About", "Login", "Signup") or page not in LOGGED_IN_NAV:
            page = "Dashboard"
            st.session_state["page"] = page
    else:
        top_nav()
        if page in PROTECTED:
            st.warning("Please log in first.")
            page = "Login"

    flash = st.session_state.pop("flash", None)
    if flash:
        st.success(flash)

    if page == "Home":
        landing.show(dm)
    elif page == "About":
        landing.show_about()
    elif page == "Services":
        services.show(dm)
    elif page == "Signup":
        auth.show_signup(dm)
    elif page == "Login":
        auth.show_login(dm)
    elif page == "Dashboard":
        dashboard.show(user, manager, dm)
    elif page == "New Booking":
        booking.show_new_booking(user, dm, manager)
    elif page == "My Bookings":
        booking.show_my_bookings(user, manager)
    elif page == "Profile":
        profile.show(user)

    with warn_box:
        for w in dm.warnings:
            st.warning(w)


main()
