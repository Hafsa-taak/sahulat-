"""Landing page and About page."""
import streamlit as st

from modules.booking import load_services
from utils.helpers import esc, go_to, image_html

FEATURED = ["Plumbing", "Electrical", "Home Cleaning", "Appliance Repair"]


def show_about():
    st.header("About Us")
    st.write("SAHULAT is a household services booking platform built for Karachi. We connect families "
             "with help for everyday home needs, from a leaking tap to a full house move, through one simple booking flow.")
    st.write("Our service hubs are spread across the city so that help is sent from the nearest hub, "
             "and every price is shown up front before you confirm.")


def show(dm):
    left, right = st.columns([1.1, 1])
    with left:
        st.markdown('<div class="sh-hero-text"><h1>Trusted Help for Every Corner of Your Home</h1>'
                    '<p class="sh-tagline">Your Home, Our Responsibility.</p>'
                    '<p>Book plumbing, electrical, cleaning, repairs and more in a few clicks, with a transparent price estimate.</p></div>',
                    unsafe_allow_html=True)
        b1, b2, _ = st.columns([1, 1, 1])
        b1.button("Get Started", type="primary", on_click=go_to, args=("Signup",), key="land_start")
        b2.button("Explore Services", on_click=go_to, args=("Services",), key="land_explore")
    with right:
        st.markdown(image_html("assets/cover.png", "SAHULAT", "sh-img sh-cover"), unsafe_allow_html=True)

    st.subheader("Popular services")
    services = load_services(dm)
    cols = st.columns(4)
    for col, name in zip(cols, FEATURED):
        s = services.get(name)
        if s:
            col.markdown(f'<div class="sh-card">{image_html(s.image, s.name)}<h4>{esc(s.name)}</h4>'
                         f'<p>{esc(s.description)}</p></div>', unsafe_allow_html=True)

    st.subheader("Why choose SAHULAT")
    w = st.columns(4)
    for col, (title, text) in zip(w, [
        ("Verified providers", "Provider verification is planned for the full product."),
        ("Transparent pricing", "See labour, travel and extras before you confirm."),
        ("Nearest hub", "Your area is matched to the closest service hub."),
        ("Easy rescheduling", "Change your slot or cancel from My Bookings."),
    ]):
        col.markdown(f'<div class="sh-card sh-why"><h4>{esc(title)}</h4><p>{esc(text)}</p></div>', unsafe_allow_html=True)

    show_about()
    st.markdown('<div class="sh-footer"><b>SAHULAT</b> - Your Home, Our Responsibility.<br>'
                'Demo contact: 021-000-0000 (fictional) | All prices and hubs are hypothetical demo values.<br>'
                '&copy; 2026 SAHULAT</div>', unsafe_allow_html=True)
