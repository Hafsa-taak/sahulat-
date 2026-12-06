"""Profile page (read-only)."""
import streamlit as st

from modules.auth import logout
from utils.helpers import format_date


def show(user):
    st.title("My Profile")
    st.write(f"**Name:** {user.full_name}")
    st.write(f"**Email:** {user.email}")
    st.write(f"**Phone:** {user.phone}")
    st.write(f"**Area:** {user.area}")
    st.write(f"**Member since:** {format_date(user.created_at[:10])}")
    st.button("Logout", on_click=logout, key="profile_logout")
