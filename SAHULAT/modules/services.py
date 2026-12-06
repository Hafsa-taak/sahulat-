"""Services page: nine cards, three per row."""
import streamlit as st

from modules.booking import load_services
from utils.helpers import esc, format_currency, go_to, image_html


def _book(name):
    st.session_state["selected_service"] = name
    if st.session_state.get("user_id"):
        st.session_state["page"] = "New Booking"
    else:
        st.session_state["after_login"] = "New Booking"
        st.session_state["page"] = "Login"
        st.session_state["flash"] = "Please log in to book this service."


def show(dm):
    st.title("Our Services")
    st.caption("Rates shown are hypothetical demo rates.")
    items = list(load_services(dm).values())
    for i in range(0, len(items), 3):
        cols = st.columns(3)
        for col, s in zip(cols, items[i:i + 3]):
            with col:
                st.markdown(f'<div class="sh-card">{image_html(s.image, s.name)}<h4>{esc(s.name)}</h4>'
                            f'<p>{esc(s.description)}</p>'
                            f'<p class="sh-rate">From {format_currency(s.hourly_rate)}/hr (demo rate)</p></div>',
                            unsafe_allow_html=True)
                st.button("Book Now", key=f"book_{s.service_id}", on_click=_book, args=(s.name,))
