import copy
from datetime import datetime


class Booking:
    # Every field of bookings.json with its default (Plan section 11)
    FIELDS = {
        "booking_id": "", "user_id": "", "service": "", "area": "", "hub_id": "", "hub_name": "",
        "distance_km": 0, "difficulty": "Basic", "estimated_hours": 1, "base_price": 0,
        "travel_charges": 0, "extra_charges": 0, "total_price": 0,
        "appointment_date": "", "appointment_time": "", "status": "Pending",
        "cancellation_fee": 0, "created_at": "", "work_description": "", "extra_options": [],
    }

    def __init__(self, **data):
        for key, default in Booking.FIELDS.items():
            setattr(self, key, data.get(key, copy.deepcopy(default)))

    def to_dict(self):
        return {k: getattr(self, k) for k in Booking.FIELDS}

    @classmethod
    def from_dict(cls, d):
        return cls(**{k: v for k, v in d.items() if k in Booking.FIELDS})

    def appointment_datetime(self):
        return datetime.strptime(f"{self.appointment_date} {self.appointment_time}", "%Y-%m-%d %H:%M")

    def is_pending(self):
        return self.status == "Pending"

    def is_cancelled(self):
        return self.status == "Cancelled"
