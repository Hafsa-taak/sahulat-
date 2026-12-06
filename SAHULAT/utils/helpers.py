"""Small shared helpers: formatting, IDs, date/time, image HTML."""
import base64
import html
from datetime import datetime
from functools import lru_cache
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


def now():
    """Current Karachi time as a naive datetime (falls back to local time)."""
    try:
        from zoneinfo import ZoneInfo
        return datetime.now(ZoneInfo("Asia/Karachi")).replace(tzinfo=None)
    except Exception:
        return datetime.now()


def esc(text):
    return html.escape(str(text))


def round_rupees(value):
    """Round to the nearest whole rupee (halves go up)."""
    return int(value + 0.5)


def format_currency(amount):
    return f"Rs. {int(round(amount)):,}"


def format_date(date_str):
    try:
        return datetime.strptime(date_str, "%Y-%m-%d").strftime("%d %b %Y")
    except (ValueError, TypeError):
        return str(date_str)


def format_time(time_str):
    try:
        return datetime.strptime(time_str, "%H:%M").strftime("%I:%M %p").lstrip("0")
    except (ValueError, TypeError):
        return str(time_str)


def format_distance(km):
    return f"{km:g} km"


def new_user_id(users):
    highest = 0
    for u in users:
        try:
            highest = max(highest, int(str(u.get("user_id", "U0"))[1:]))
        except ValueError:
            continue
    return f"U{highest + 1:04d}"


def go_to(page):
    import streamlit as st
    st.session_state["page"] = page


@lru_cache(maxsize=64)
def _data_uri(rel_path):
    path = BASE_DIR / rel_path
    if not path.is_file():
        return None
    mime = "image/png" if path.suffix.lower() == ".png" else "image/jpeg"
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()


def image_html(rel_path, label="", css_class="sh-img"):
    """Image as HTML so every card aligns; neutral placeholder if file is missing."""
    uri = _data_uri(rel_path) if rel_path else None
    if uri:
        return f'<img class="{css_class}" src="{uri}" alt="{esc(label)}">'
    return f'<div class="{css_class} sh-placeholder">{esc(label)}</div>'
