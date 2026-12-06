"""One CSS string and the function that injects it."""
import streamlit as st

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap');
.stApp, .stApp p, .stApp label, .stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp button,
.stApp input, .stApp textarea, .sh-card, .sh-table { font-family: 'Poppins', 'Segoe UI', sans-serif; }
.stApp { background: #F4F6FA; }
h1, h2, h3, h4 { color: #101F3C; }

/* Buttons */
.stButton > button { border: 1px solid #1E3A5F; color: #1E3A5F; background: #FFFFFF; border-radius: 8px; font-weight: 500; }
.stButton > button:hover { border-color: #D8B56D; color: #101F3C; }
.stButton > button[kind="primary"], .stButton > button[data-testid="stBaseButton-primary"],
.stFormSubmitButton > button { background: #D8B56D; color: #101F3C; border: none; font-weight: 600; }

/* Sidebar */
section[data-testid="stSidebar"] { background: #101F3C; }
section[data-testid="stSidebar"] p, section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] h1, section[data-testid="stSidebar"] h2, section[data-testid="stSidebar"] h3,
section[data-testid="stSidebar"] span { color: #FFFFFF; }
section[data-testid="stSidebar"] .stButton > button { background: transparent; color: #FFFFFF; border: 1px solid #1E3A5F; width: 100%; text-align: left; }
section[data-testid="stSidebar"] .stButton > button:hover { border-color: #D8B56D; color: #D8B56D; }

/* Cards */
.sh-card { background: #FFFFFF; border: 1px solid #E3E8F0; border-top: 3px solid #1E3A5F; border-radius: 12px;
  padding: 14px; margin-bottom: 10px; box-shadow: 0 2px 8px rgba(16,31,60,0.08); }
.sh-card h4 { margin: 8px 0 4px 0; }
.sh-card p { margin: 0 0 6px 0; font-size: 0.9rem; color: #33415c; }
.sh-img { width: 100%; aspect-ratio: 16 / 9; object-fit: cover; border-radius: 8px; display: block; }
.sh-cover { aspect-ratio: 4 / 3; }
.sh-placeholder { background: #E3E8F0; color: #1E3A5F; display: flex; align-items: center; justify-content: center; font-weight: 600; }
.sh-rate { color: #1E3A5F !important; font-weight: 600; }
.sh-stat { text-align: center; }
.sh-num { font-size: 2rem; font-weight: 700; color: #101F3C; }
.sh-row { border-top: 1px solid #E3E8F0; }
.sh-why { border-top-color: #D8B56D; }
.sh-hero-text h1 { font-size: 2.2rem; }
.sh-tagline { color: #1E3A5F; font-weight: 600; font-size: 1.1rem; }

/* Navigation text and footer */
.sh-brand { color: #101F3C; font-weight: 700; font-size: 1.5rem; letter-spacing: 1px; }
.sh-footer { background: #101F3C; color: #FFFFFF; padding: 18px; border-radius: 12px; margin-top: 24px; text-align: center; font-size: 0.85rem; }

/* Badges and tables */
.sh-badge { padding: 2px 10px; border-radius: 12px; font-size: 0.8rem; font-weight: 600; margin-left: 6px; }
.sh-pending { background: #F6EBD0; color: #101F3C; }
.sh-completed { background: #DCEFE3; color: #1d5c34; }
.sh-cancelled { background: #E6E8EE; color: #4a5568; }
.sh-table { width: 100%; border-collapse: collapse; background: #FFFFFF; border-radius: 8px; overflow: hidden; margin: 6px 0 12px 0; }
.sh-table td { padding: 8px 12px; border-bottom: 1px solid #E3E8F0; color: #101F3C; }
.sh-table td:last-child { text-align: right; white-space: nowrap; }
.sh-total td { background: #D8B56D; font-weight: 700; color: #101F3C; }
</style>
"""


def inject_css():
    st.markdown(CSS, unsafe_allow_html=True)
