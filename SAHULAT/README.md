# SAHULAT — Your Home, Our Responsibility.

Household services booking web app for Karachi (hackathon demo). Python + Streamlit, seven small classes, JSON storage.

> **Disclaimer:** all prices, hub distances, fees and rules are hypothetical demonstration values, not real market quotations or real Karachi logistics data. Demo accounts are fictional.

## Run
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Demo account (fictional, seeded)
- Email: `demo@example.com`
- Password: `Demo@1234`
- Seeded with 3 Pending, 1 Completed, 1 Cancelled bookings (dashboard shows 5 / 3 / 1 / 1).

Or sign up with your own details. The app recreates any missing JSON file with defaults.

## Demo mode
Tick **Demo mode** in the sidebar to get a button that marks your oldest Pending booking as Completed (customers cannot complete their own work).

## Demo script (3–5 min)
Landing → Signup → Login → New Booking (Plumbing / Gulshan-e-Iqbal / Medium / 2 h / Urgent = Rs. 2,650) → My Bookings → book a slot under 2 h away and cancel it (fee Rs. 265) → Dashboard.

## Rules implemented
- Price = hourly rate × hours × difficulty (1.0 / 1.25 / 1.5) + travel band + extras, rounded to whole rupees; recalculated server-side at confirmation.
- Cancellation: more than 2 h before = Rs. 0; within 2 h = 10% of total price. Only Pending bookings can be cancelled or rescheduled. Price is unchanged on reschedule.
- Hours: 1–8 in half-hour steps. Appointments 09:00–20:00. Times use Asia/Karachi.

## Known limits (demo)
No rate limiting, no email verification, no password reset, no profile editing, single-user JSON storage.
Passwords are hashed with PBKDF2-SHA256 and a per-user salt; never stored in plain text.

## Structure
See `documentation/project_plan.md` for the full plan, `tests/test_cases.md` for tests.
Placeholder images in `assets/` can be replaced with real photos using the same file names.
