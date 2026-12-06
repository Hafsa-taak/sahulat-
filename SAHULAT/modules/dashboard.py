"""Customer dashboard."""
import streamlit as st

from modules.booking import load_services, status_badge
from utils.helpers import esc, format_currency, format_date, go_to, image_html


def show(user, manager, dm):
    st.title(f"Welcome back, {user.full_name}")
    stats = manager.get_stats(user.user_id)
    cols = st.columns(4)
    for col, (label, key) in zip(cols, [("Total Bookings", "total"), ("Pending", "pending"),
                                        ("Completed", "completed"), ("Cancelled", "cancelled")]):
        col.markdown(f'<div class="sh-card sh-stat"><div class="sh-num">{stats[key]}</div>'
                     f'<div>{label}</div></div>', unsafe_allow_html=True)

    st.button("Quick Book", type="primary", on_click=go_to, args=("New Booking",), key="dash_quick")

    st.subheader("Featured services")
    featured = list(load_services(dm).values())[:3]
    for col, s in zip(st.columns(3), featured):
        col.markdown(f'<div class="sh-card">{image_html(s.image, s.name)}<h4>{esc(s.name)}</h4>'
                     f'<p>{esc(s.description)}</p></div>', unsafe_allow_html=True)

    st.subheader("Recent bookings")
    recent = manager.get_user_bookings(user.user_id)[:5]
    if not recent:
        st.info("No bookings yet. Click Quick Book to create one.")
    for b in recent:
        st.markdown(f'<div class="sh-card sh-row"><b>{esc(b.booking_id)}</b> &middot; {esc(b.service)} &middot; '
                    f'{format_date(b.appointment_date)} &middot; {format_currency(b.total_price)} '
                    f'{status_badge(b.status)}</div>', unsafe_allow_html=True)
