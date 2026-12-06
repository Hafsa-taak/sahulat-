"""Cancellation fee rule and the cancel / reschedule screens."""
from datetime import timedelta

import streamlit as st

from utils.helpers import format_currency, format_date, format_time, now, round_rupees

CANCEL_WINDOW_HOURS = 2
LATE_FEE_RATE = 0.10


def cancellation_fee(total_price, appointment_dt, current_time):
    """Rs. 0 if more than 2 hours before the appointment, else 10% of total price."""
    if appointment_dt - current_time > timedelta(hours=CANCEL_WINDOW_HOURS):
        return 0
    return round_rupees(total_price * LATE_FEE_RATE)


def render_booking_actions(booking, manager, user_id):
    """Cancel + Reschedule controls for one booking (Pending only)."""
    if not booking.is_pending():
        st.caption("No further actions are available for this booking.")
        return

    bid = booking.booking_id
    left, right = st.columns(2)

    with left:
        st.markdown("**Reschedule**")
        today = now().date()
        current = booking.appointment_datetime()
        new_date = st.date_input("New date", value=max(current.date(), today), min_value=today, key=f"rs_date_{bid}")
        new_time = st.time_input("New time", value=current.time(), key=f"rs_time_{bid}", step=1800)
        if st.button("Reschedule", key=f"rs_btn_{bid}"):
            ok, msg = manager.reschedule_booking(bid, user_id, new_date, new_time)
            if ok:
                st.session_state["flash"] = msg
                st.rerun()
            else:
                st.error(msg)

    with right:
        st.markdown("**Cancel**")
        confirm_key = f"cancel_confirm_{bid}"
        if st.button("Cancel booking", key=f"cancel_btn_{bid}"):
            st.session_state[confirm_key] = True
        if st.session_state.get(confirm_key):
            fee = manager.calculate_cancellation_fee(booking, now())
            if fee:
                st.warning(f"This is within {CANCEL_WINDOW_HOURS} hours of the appointment. Cancellation fee: {format_currency(fee)}.")
            else:
                st.info("No cancellation fee applies (more than 2 hours before the appointment).")
            c1, c2 = st.columns(2)
            if c1.button("Confirm cancellation", key=f"cancel_yes_{bid}", type="primary"):
                ok, msg, _ = manager.cancel_booking(bid, user_id)
                st.session_state.pop(confirm_key, None)
                if ok:
                    st.session_state["flash"] = msg
                    st.rerun()
                else:
                    st.error(msg)
            if c2.button("Keep booking", key=f"cancel_no_{bid}"):
                st.session_state.pop(confirm_key, None)
                st.rerun()
