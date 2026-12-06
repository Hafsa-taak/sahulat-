"""Signup, login and logout screens + session handling."""
import streamlit as st

from models.user import User
from modules import validation as v
from modules.hubs import get_all_areas, load_hubs
from utils.helpers import go_to, new_user_id, now


def get_current_user(dm):
    uid = st.session_state.get("user_id")
    if not uid:
        return None
    for u in dm.load("users.json"):
        if u.get("user_id") == uid:
            return User.from_dict(u)
    st.session_state["user_id"] = None  # stale session
    return None


def logout():
    for key in [k for k in st.session_state if k.startswith(("bk_", "rs_", "cancel_"))]:
        del st.session_state[key]
    st.session_state["user_id"] = None
    st.session_state.pop("selected_service", None)
    st.session_state["page"] = "Home"


def show_signup(dm):
    st.title("Create your SAHULAT account")
    areas = get_all_areas(load_hubs(dm))
    with st.form("signup_form"):
        name = st.text_input("Full name")
        email = st.text_input("Email")
        phone = st.text_input("Phone", placeholder="03001234567")
        area = st.selectbox("Karachi area", areas)
        pw = st.text_input("Password (min 8 characters)", type="password")
        pw2 = st.text_input("Confirm password", type="password")
        submitted = st.form_submit_button("Create Account", type="primary")

    if submitted:
        for ok, msg in (v.validate_required(name, email, phone, pw, pw2), v.validate_full_name(name),
                        v.validate_email(email), v.validate_phone(phone), v.validate_password(pw, pw2)):
            if not ok:
                st.error(msg)
                return
        if area not in areas:
            st.error("Please choose a valid area.")
            return
        email_clean = email.strip().lower()
        users = dm.load("users.json")
        if any(u.get("email") == email_clean for u in users):
            st.error("An account with this email already exists.")
            return
        user = User(new_user_id(users), name.strip(), email_clean, v.normalize_phone(phone), area,
                    User.hash_password(pw), now().isoformat(timespec="seconds"))
        users.append(user.to_dict())
        if not dm.save("users.json", users):
            st.error("Could not save. Please try again.")
            return
        st.session_state["flash"] = "Account created. Please log in."
        go_to("Login")
        st.rerun()

    st.button("Already have an account? Log in", on_click=go_to, args=("Login",))


def show_login(dm):
    st.title("Log in to SAHULAT")
    with st.form("login_form"):
        email = st.text_input("Email")
        pw = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Login", type="primary")

    if submitted:
        ok, msg = v.validate_required(email, pw)
        if not ok:
            st.error(msg)
            return
        found = next((User.from_dict(u) for u in dm.load("users.json")
                      if u.get("email") == email.strip().lower()), None)
        if found is None or not found.check_password(pw):
            st.error("Invalid email or password.")  # generic: never reveals which was wrong
            return
        st.session_state["user_id"] = found.user_id
        st.session_state["page"] = st.session_state.pop("after_login", "Dashboard")
        st.rerun()

    st.button("New here? Create an account", on_click=go_to, args=("Signup",))
