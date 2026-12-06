"""BookingManager class + New Booking and My Bookings screens."""
from datetime import date, datetime, time, timedelta

import streamlit as st

from models.booking import Booking
from models.service import Service
from modules import validation as v
from modules.calculator import PriceCalculator
from modules.cancellation import cancellation_fee, render_booking_actions
from modules.hubs import find_hub_for_area, get_all_areas, load_hubs
from utils.helpers import (esc, format_currency, format_date, format_distance,
                           format_time, now)

DIFFICULTIES = ["Basic", "Medium", "Complex"]


# --------------------------------------------------------------------------
# BookingManager: the only class that changes booking records
# --------------------------------------------------------------------------
class BookingManager:
    def __init__(self, data_manager):
        self.dm = data_manager

    def _all(self):
        data = self.dm.load("bookings.json")
        return data if isinstance(data, list) else []

    def generate_booking_id(self, appointment_date, bookings=None):
        bookings = self._all() if bookings is None else bookings
        prefix = f"BK-{str(appointment_date).replace('-', '')}-"
        highest = 0
        for b in bookings:
            bid = str(b.get("booking_id", ""))
            if bid.startswith(prefix):
                try:
                    highest = max(highest, int(bid[len(prefix):]))
                except ValueError:
                    pass
        existing = {b.get("booking_id") for b in bookings}
        n = highest + 1
        while f"{prefix}{n:04d}" in existing:  # uniqueness check before saving
            n += 1
        return f"{prefix}{n:04d}"

    def create_booking(self, user, form_data, price):
        """Return (Booking, "") or (None, error message)."""
        bookings = self._all()
        appt_date = form_data["appointment_date"]
        booking = Booking(
            booking_id=self.generate_booking_id(appt_date, bookings),
            user_id=user.user_id,
            service=form_data["service"],
            area=form_data["area"],
            hub_id=price["hub_id"],
            hub_name=price["hub_name"],
            distance_km=price["distance_km"],
            difficulty=form_data["difficulty"],
            estimated_hours=form_data["estimated_hours"],
            base_price=price["base_price"],
            travel_charges=price["travel_charges"],
            extra_charges=price["extra_charges"],
            total_price=price["total_price"],
            appointment_date=appt_date,
            appointment_time=form_data["appointment_time"],
            status="Pending",
            cancellation_fee=0,
            created_at=now().isoformat(timespec="seconds"),
            work_description=form_data["work_description"],
            extra_options=form_data["extra_options"],
        )
        bookings.append(booking.to_dict())
        if not self.dm.save("bookings.json", bookings):
            return None, "Could not save. Please try again."
        return booking, ""

    def get_user_bookings(self, user_id):
        mine = [Booking.from_dict(b) for b in self._all() if b.get("user_id") == user_id]
        return sorted(mine, key=lambda b: (b.created_at, b.booking_id), reverse=True)

    def get_booking(self, booking_id, user_id):
        """Ownership check: fetched by booking_id AND user_id."""
        for b in self._all():
            if b.get("booking_id") == booking_id:
                if b.get("user_id") != user_id:
                    return None, "You cannot access this booking."
                return Booking.from_dict(b), ""
        return None, "Booking not found."

    def calculate_cancellation_fee(self, booking, current_time):
        return cancellation_fee(booking.total_price, booking.appointment_datetime(), current_time)

    def _update(self, booking_id, user_id, changes):
        bookings = self._all()
        for i, b in enumerate(bookings):
            if b.get("booking_id") == booking_id and b.get("user_id") == user_id:
                bookings[i].update(changes)
                return self.dm.save("bookings.json", bookings)
        return False

    def cancel_booking(self, booking_id, user_id, current_time=None):
        """Return (ok, message, fee)."""
        current_time = current_time or now()
        booking, err = self.get_booking(booking_id, user_id)
        if booking is None:
            return False, err, 0
        if booking.is_cancelled():
            return False, "This booking is already cancelled.", 0
        if not booking.is_pending():
            return False, "Only Pending bookings can be cancelled.", 0
        fee = self.calculate_cancellation_fee(booking, current_time)
        if not self._update(booking_id, user_id, {"status": "Cancelled", "cancellation_fee": fee}):
            return False, "Could not save. Please try again.", 0
        msg = f"Booking {booking_id} cancelled. Fee: {format_currency(fee)}."
        return True, msg, fee

    def reschedule_booking(self, booking_id, user_id, new_date, new_time, current_time=None):
        """Return (ok, message). Price is unchanged in this demo."""
        current_time = current_time or now()
        booking, err = self.get_booking(booking_id, user_id)
        if booking is None:
            return False, err
        if not booking.is_pending():
            return False, "Only Pending bookings can be rescheduled."
        ok, msg = v.validate_appointment(new_date, new_time, current_time)
        if not ok:
            return False, msg
        changes = {"appointment_date": new_date.strftime("%Y-%m-%d"),
                   "appointment_time": new_time.strftime("%H:%M")}
        if not self._update(booking_id, user_id, changes):
            return False, "Could not save. Please try again."
        return True, f"Booking {booking_id} moved to {format_date(changes['appointment_date'])} at {format_time(changes['appointment_time'])}."

    def complete_oldest_pending(self, user_id):
        """Demo action: mark the user's oldest Pending booking as Completed."""
        pending = [b for b in self.get_user_bookings(user_id) if b.is_pending()]
        if not pending:
            return False, "No Pending bookings to complete."
        oldest = pending[-1]
        self._update(oldest.booking_id, user_id, {"status": "Completed"})
        return True, f"Demo: {oldest.booking_id} marked Completed."

    def get_stats(self, user_id):
        mine = self.get_user_bookings(user_id)
        return {
            "total": len(mine),
            "pending": sum(b.status == "Pending" for b in mine),
            "completed": sum(b.status == "Completed" for b in mine),
            "cancelled": sum(b.status == "Cancelled" for b in mine),
        }


# --------------------------------------------------------------------------
# Helpers shared by screens
# --------------------------------------------------------------------------
def load_services(dm):
    data = dm.load("services.json")
    extras = data.get("extra_options", {})
    return {s["name"]: Service.from_dict(s, extras) for s in data.get("services", []) if "name" in s}


def status_badge(status):
    css = {"Pending": "pending", "Completed": "completed", "Cancelled": "cancelled"}.get(status, "pending")
    return f'<span class="sh-badge sh-{css}">{esc(status)}</span>'


def _signature(service, area, difficulty, hours, extras):
    return (service, area, difficulty, float(hours), tuple(sorted(extras)))


# --------------------------------------------------------------------------
# New Booking screen: the twelve steps from Plan section 4E
# --------------------------------------------------------------------------
def show_new_booking(user, dm, manager):
    st.title("New Booking")

    if st.session_state.pop("bk_reset", False):
        for key in [k for k in st.session_state if k.startswith("bk_")]:
            del st.session_state[key]

    services = load_services(dm)
    hubs = load_hubs(dm)
    areas = get_all_areas(hubs)
    if not services or not areas:
        st.error("Service data is unavailable. Please try again later.")
        return
    names = list(services)
    extra_names = list(next(iter(services.values())).extra_options)
    calculator = PriceCalculator()

    preselect = st.session_state.pop("selected_service", None)
    if preselect in names:
        st.session_state["bk_service"] = preselect
    st.session_state.setdefault("bk_area", user.area if user.area in areas else areas[0])
    st.session_state.setdefault("bk_difficulty", "Basic")
    st.session_state.setdefault("bk_hours", 1.0)
    st.session_state.setdefault("bk_date", now().date() + timedelta(days=1))
    st.session_state.setdefault("bk_time", time(11, 0))

    st.caption("All prices are hypothetical demo values.")
    service_name = st.selectbox("1. Service", names, key="bk_service")                      # step 1
    area = st.selectbox("2. Area", areas, key="bk_area")                                   # step 2
    description = st.text_area("3. Work description", key="bk_desc", max_chars=500,
                               placeholder="e.g. Leaking kitchen tap")                     # step 3
    difficulty = st.radio("4. Difficulty", DIFFICULTIES, horizontal=True, key="bk_difficulty")  # step 4
    hours = st.number_input("5. Estimated hours", min_value=1.0, max_value=8.0, step=0.5, key="bk_hours")  # 5
    extras = st.multiselect("6. Additional work", extra_names, key="bk_extras")            # step 6

    hub = find_hub_for_area(area, hubs)
    distance = hub.get_distance(area) if hub else None
    c1, c2 = st.columns(2)
    c1.text_input("7. Assigned hub", value=f"{hub.hub_id} {hub.name}" if hub else "No hub for this area", disabled=True)
    c2.text_input("8. Estimated distance", value=format_distance(distance) if distance is not None else "-", disabled=True)

    service = services.get(service_name)
    if st.button("9. Calculate Estimated Price", type="primary"):                          # step 9
        ok, msg = v.validate_description(description)
        if not ok:
            st.error(msg)
        else:
            result = calculator.calculate(service, hours, difficulty, hub, area, extras)
            if "error" in result:
                st.error(result["error"])
                st.session_state.pop("bk_calc", None)
            else:
                st.session_state["bk_calc"] = {"sig": _signature(service_name, area, difficulty, hours, extras),
                                               "result": result}

    st.subheader("10. Date and time")                                                      # step 10
    d1, d2 = st.columns(2)
    appt_date = d1.date_input("Date", min_value=now().date(), key="bk_date")
    appt_time = d2.time_input("Time (09:00 to 20:00)", key="bk_time", step=1800)

    st.subheader("11. Price breakdown")                                                    # step 11
    calc = st.session_state.get("bk_calc")
    current_sig = _signature(service_name, area, difficulty, hours, extras)
    fresh = bool(calc) and calc["sig"] == current_sig
    if calc and not fresh:
        st.warning("Inputs changed. Please click Calculate Estimated Price again.")
    elif fresh:
        r = calc["result"]
        st.markdown(
            f"""<table class="sh-table">
            <tr><td>Labour ({format_currency(service.hourly_rate)} x {hours:g} h x {r['multiplier']:g})</td><td>{format_currency(r['base_price'])}</td></tr>
            <tr><td>Travel ({esc(r['hub_name'])}, {format_distance(r['distance_km'])})</td><td>{format_currency(r['travel_charges'])}</td></tr>
            <tr><td>Extra work</td><td>{format_currency(r['extra_charges'])}</td></tr>
            <tr class="sh-total"><td>Total estimated price</td><td>{format_currency(r['total_price'])}</td></tr>
            </table>""", unsafe_allow_html=True)
    else:
        st.info("Click Calculate Estimated Price to see the breakdown.")

    if st.button("12. Confirm Booking", type="primary", disabled=not fresh):               # step 12
        _confirm_booking(user, manager, calculator, service, service_name, area, hub, description,
                         difficulty, hours, extras, appt_date, appt_time)


def _confirm_booking(user, manager, calculator, service, service_name, area, hub, description,
                     difficulty, hours, extras, appt_date, appt_time):
    """Server-side re-validation and re-pricing; the browser's number is never trusted."""
    for ok, msg in (v.validate_description(description), v.validate_hours(hours),
                    v.validate_appointment(appt_date, appt_time, now())):
        if not ok:
            st.error(msg)
            return
    price = calculator.calculate(service, hours, difficulty, hub, area, extras)
    if "error" in price:
        st.error(price["error"])
        return
    form = {"service": service_name, "area": area, "difficulty": difficulty,
            "estimated_hours": float(hours) if float(hours) % 1 else int(hours),
            "appointment_date": appt_date.strftime("%Y-%m-%d"),
            "appointment_time": appt_time.strftime("%H:%M"),
            "work_description": description.strip(), "extra_options": list(extras)}
    booking, err = manager.create_booking(user, form, price)
    if booking is None:
        st.error(err)
        return
    st.session_state["flash"] = f"Booking confirmed! Your booking ID is {booking.booking_id} (Pending)."
    st.session_state["bk_reset"] = True
    st.session_state["page"] = "My Bookings"
    st.rerun()


# --------------------------------------------------------------------------
# My Bookings screen
# --------------------------------------------------------------------------
def show_my_bookings(user, manager):
    st.title("My Bookings")
    bookings = manager.get_user_bookings(user.user_id)
    if not bookings:
        st.info("You have no bookings yet. Use New Booking to make your first one.")
        return
    for b in bookings:
        title = f"{b.booking_id}  |  {b.service}  |  {format_date(b.appointment_date)}  |  {b.status}"
        with st.expander(title):
            st.markdown(status_badge(b.status), unsafe_allow_html=True)
            st.write(f"**Service:** {b.service} ({b.difficulty}, {b.estimated_hours:g} h)")
            st.write(f"**Appointment:** {format_date(b.appointment_date)} at {format_time(b.appointment_time)}")
            st.write(f"**Area / Hub:** {b.area} / {b.hub_id} {b.hub_name} ({format_distance(b.distance_km)})")
            if b.extra_options:
                st.write("**Extras:** " + ", ".join(b.extra_options))
            if b.work_description:
                st.write("**Work description:**")
                st.text(b.work_description)  # plain text: user input is never rendered as HTML
            st.markdown(
                f"""<table class="sh-table">
                <tr><td>Labour</td><td>{format_currency(b.base_price)}</td></tr>
                <tr><td>Travel</td><td>{format_currency(b.travel_charges)}</td></tr>
                <tr><td>Extra work</td><td>{format_currency(b.extra_charges)}</td></tr>
                <tr class="sh-total"><td>Total</td><td>{format_currency(b.total_price)}</td></tr>
                </table>""", unsafe_allow_html=True)
            if b.is_cancelled():
                st.write(f"**Cancellation fee charged:** {format_currency(b.cancellation_fee)}")
            render_booking_actions(b, manager, user.user_id)
