"""All input checks. Each returns (True, "") or (False, message). No UI here."""
import re
from datetime import datetime, time

EMAIL_RE = re.compile(r"^[a-z0-9._%+\-]+@[a-z0-9\-]+(\.[a-z0-9\-]+)*\.[a-z]{2,}$")


def validate_required(*values):
    for v in values:
        if v is None or not str(v).strip():
            return False, "Please fill in all fields."
    return True, ""


def validate_full_name(name):
    if len(str(name).strip()) < 2:
        return False, "Enter your full name."
    return True, ""


def validate_email(email):
    if not EMAIL_RE.match(str(email).strip().lower()):
        return False, "Enter a valid email address."
    return True, ""


def normalize_phone(phone):
    p = re.sub(r"[\s\-]", "", str(phone))
    if p.startswith("+92"):
        p = "0" + p[3:]
    return p


def validate_phone(phone):
    if not re.fullmatch(r"03\d{9}", normalize_phone(phone)):
        return False, "Enter a valid phone, e.g. 03001234567."
    return True, ""


def validate_password(password, confirm):
    if len(password) < 8:
        return False, "Password must be at least 8 characters."
    if password != confirm:
        return False, "Passwords do not match."
    return True, ""


def validate_hours(hours):
    try:
        h = float(hours)
    except (TypeError, ValueError):
        return False, "Hours must be between 1 and 8."
    if not 1 <= h <= 8 or (h * 2) % 1 != 0:
        return False, "Hours must be between 1 and 8 (whole or half hours)."
    return True, ""


def validate_description(text):
    n = len(str(text).strip())
    if n == 0:
        return False, "Describe the work needed."
    if n < 10 or n > 500:
        return False, "Describe the work needed (10 to 500 characters)."
    return True, ""


def validate_appointment(date_obj, time_obj, now):
    try:
        slot = datetime.combine(date_obj, time_obj)
    except (TypeError, ValueError):
        return False, "Invalid date or time."
    if not time(9, 0) <= time_obj <= time(20, 0):
        return False, "Appointments are available between 09:00 and 20:00."
    if slot <= now:
        return False, "Choose a future time."
    return True, ""
