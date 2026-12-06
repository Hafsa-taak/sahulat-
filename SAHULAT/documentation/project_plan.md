SAHULAT — Master Project Plan
Your Home, Our Responsibility.
Planning document only. No source code is included or implied. All prices, distances,
hubs, fees and rules in this plan are hypothetical hackathon demonstration values, not
real market quotations or real Karachi logistics data.
1. Executive Project Overview
What it is. SAHULAT is a household services booking web app for Karachi. A customer
signs up, logs in, browses nine home services, gets an estimated price, books an
appointment, and later views, cancels or reschedules the booking.
Stack (kept simple on purpose).
Python + Streamlit: Streamlit turns Python scripts into web pages, so no
HTML/JavaScript knowledge is needed.
OOP: seven small classes (User, Booking, Service, ServiceHub, PriceCalculator,
BookingManager, DataManager) with no inheritance.
JSON files for storage: human-readable, no database setup, perfect for a six-hour
demo.
Constraints. 6 hours, beginner developer, no external APIs (no Google Maps), no
enterprise extras.
Guiding principle. The core path Signup → Login → New Booking → Price → Confirm → My
Bookings must work before anything decorative is touched.
Real vs demo information.
Item Status
Brand name, tagline, nine service names, five hub
names and area mapping
Proposed by the project brief
Hourly rates, extra-work prices Fictional demo values
Hub-to-area distances and travel bands Fictional demo values
Cancellation policy (2 hours, 10%) Proposed demo rule
Page 1 of 30

Structural improvement (explained before changing, as required). The mandatory folder
structure has no file named for the classes PriceCalculator, BookingManager and
DataManager, so this plan maps them onto existing files (see Section 9). One optional
addition is suggested: a .streamlit/config.toml file to set the theme colours (Section
10). The core structure is otherwise unchanged. No other folders are added.
2. Features and Requirements
2.1 Feature matrix
For every major feature: what it does, how it works, which file implements it, which data it
needs, how it is tested.
Item Status
Customer data Created by testers during the demo
only
# Feature What it does How it works File Data Test
F1 Landing page Introduces
SAHULAT, funnels
to
signup/services
Static layout with
columns, images,
buttons that set
the current page
modules/landing.py services.json,
assets
Manual: all
buttons
navigate
(T-UI)
F2 Signup Creates an
account
Validate fields,
check duplicate
email, hash
password, save
user
modules/auth.py,
validation.py
users.json TC-02, TC04
F3 Login /
Logout
Starts/ends a
session
Compare hash,
store user_id in
st.session_state;
logout clears it
modules/auth.py users.json TC-05
F4 Dashboard Shows stats,
featured services,
recent bookings
Count bookings by
status for the
logged-in user
modules/dashboard.py bookings.json,
services.json
TC-06
F5 Services
page
Lists nine
services with
Book button
Loop over
services.json,
render cards
modules/services.py services.json,
assets/services
Manual: 9
cards, all
buttons
work
F6 Hub
assignment
Area to hub and
distance
Dictionary lookup
in hubs.json
modules/hubs.py,
models/service_hub.py
hubs.json TC-07
F7 Price
calculator
Computes the
estimate
Formula from
Section 6
modules/calculator.py services.json,
hubs.json
TC-01, TC08
Page 2 of 30

2.2 Non-functional requirements
App must never crash on bad input; show friendly messages with st.error /
st.warning .
Works on desktop and mobile widths (Streamlit columns stack automatically).
Plain, readable code and JSON the developer can open and understand.
2.3 Feature dependencies
# Feature What it does How it works File Data Test
F8 New booking 12-step booking
form
Guided form, live
price, confirm
modules/booking.py all four JSON
files
TC-01, TC02
F9 My Bookings History, details,
status
Filter bookings by
user_id
modules/booking.py bookings.json TC-09
F10 Cancellation Cancels, applies
fee
Time check, fee
calc, status change
modules/cancellation.py bookings.json TC-03, TC10
F11 Rescheduling Moves date/time Validate new slot,
update booking
modules/cancellation.py bookings.json TC-11
F12 Profile Shows details,
logout
Read user record modules/profile.py users.json Manual
F13 Styling Palette, Poppins,
cards
CSS injected with
st.markdown
utils/styling.py none Visual
review
F14 Storage
safety
Safe read/write,
corruption
handling
DataManager with
try/except
utils/storage.py all JSON TC-12
Feature Depends on
Signup/Login validation.py, DataManager, users.json
Every page except Landing/Services (browse
only)
Session management (login)
Price calculator services.json (rates), hubs.json (distance
bands), difficulty table
New Booking Services, Hubs, Calculator, Validation,
DataManager
Dashboard Booking records existing and the status
field
Page 3 of 30

Build order that follows from this: DataManager → Validation → Auth → Services data →
Hubs → Calculator → Booking → My Bookings → Cancel/Reschedule → Dashboard →
Styling.
3. User Journey
JourneyA — New customer (happy path)
1. Opens the landing page, reads about SAHULAT, clicks Get Started.
2. Fills the Signup form; account saved; sent to Login.
3. Logs in; arrives on the Dashboard (zero bookings, four zero cards).
4. Clicks Quick Book or opens New Booking.
5. Selects Plumbing, area Gulshan-e-Iqbal, describes the leaking tap, picks Medium, 2
hours, adds Urgent Service.
6. Sees hub HUB01 Gulshan Hub, distance, and the price breakdown.
7. Picks tomorrow 11:00, confirms; receives booking ID such as BK-20261206-0001 .
8. Opens My Bookings and sees the booking as Pending.
Journey B — Returning customer. Login → Dashboard stats update → My Bookings →
view details → Reschedule or Cancel (fee shown before confirmation).
Journey C — Visitor only browsing. Landing → Explore Services → sees nine services;
clicking Book prompts login first, then continues to New Booking with that service preselected.
Journey D — Error recovery. Wrong password, duplicate email, past date and so on each
show a clear message and keep the user on the same form.
Feature Depends on
Cancellation/Reschedule Booking records, appointment datetime,
fee rule
Styling Independent, can be applied last but the
page structure must exist
Page 4 of 30

4. Page-by-Page UI/UX Specification
Navigation model. Streamlit has no built-in router for a single app.py design, so the plan
uses st.session_state['page'] (the current page name) and app.py calls the
matching module's show() function. Logged-out users see a top navigation (Home,
Services, Login, Signup). Logged-in users see a sidebar: Dashboard, Services, New
Booking, My Bookings, Profile, Logout.
A. Landing Page (modules/landing.py)
Navigation bar: logo left; Home, Services, About, Login, Signup right.
Hero: cover.png on one side; headline Trusted Help for Every Corner of Your Home;
tagline Your Home, Our Responsibility.; buttons Get Started (to Signup) and Explore
Services (to Services).
Four featured service cards (Plumbing, Electrical, Home Cleaning, Appliance Repair):
rectangular image, name, one-line description.
Why Choose SAHULAT: three or four short points (verified providers planned,
transparent pricing, nearest hub, easy rescheduling).
About Us: two short paragraphs about the Karachi household-services mission.
Footer: brand, tagline, demo contact line marked fictional, copyright.
B. Authentication (modules/auth.py)
Signup: full name, email, phone, Karachi area (dropdown from hubs.json), password,
confirm password, Create Account button.
Login: email, password, Login button; links between the two forms.
Logout clears session; password hashing; duplicate email check (details in Sections 13
and 16).
C. Customer Dashboard (modules/dashboard.py)
Greeting with the customer's name.
Four status cards in one row using st.columns(4) : Total Bookings, Pending,
Completed, Cancelled.
Featured services (three cards), Recent bookings (last five, newest first), and a Quick
Book button.
All numbers computed from bookings.json for the current user at page load.
Page 5 of 30

D. Services Page (modules/services.py)
Grid of nine cards (three per row): image, name, description, starting hourly rate
shown as demo rate, Book Now button (sets selected service, opens New Booking).
E. New Booking Page (modules/booking.py)
Follows the twelve required steps in order on one page:
1. Service (dropdown) → 2. Area (dropdown) → 3. Work description (text area, required)
→ 4. Difficulty (Basic/Medium/Complex) → 5. Estimated hours (number input, 1–8) → 6.
Additional work (multiselect) → 7. Assigned hub (read-only text) → 8. Estimated
distance (read-only) → 9. Calculate Estimated Price button → 10. Date and time
pickers → 11. Price breakdown table → 12. Confirm Booking button.
The price must be recalculated if any input changes after calculation; the Confirm button
is only active when the displayed breakdown matches current inputs.
F. My Bookings Page
List of the customer's bookings (newest first) with status badge.
Expander per booking: full details, hub, price breakdown.
Cancel (shows fee before final confirm) and Reschedule (new date/time) buttons,
only for Pending bookings.
G. Profile Page (modules/profile.py)
Name, email, phone, area, member since; Logout button. (Editing the profile is out of
scope.)
5. Service Catalogue
Nine services exactly as requested. Image files are placeholders to be added under
assets/services/ .
# Service Demo description Image file
1 Plumbing Leak repair, tap and pipe fitting, drain
unblocking
plumbing.png
Page 6 of 30

Every service record in services.json carries: id, name, description, image path, hourly
rate, extra-work options. Image fallback: if a file is missing, show a neutral placeholder so
the page does not crash.
6. Pricing Table and Calculation Logic
All values below are hypothetical hackathon demonstration values (Pakistani
Rupees), not real market quotations.
6.1 Formulas
Labour Cost = Hourly Rate × Estimated Hours × Difficulty Multiplier
Total Estimated Price = Labour Cost + Travel Charges + Extra Work Charges
# Service Demo description Image file
2 Electrical Wiring faults, switches, fans and lighting
installation
electrical.png
3 Home Cleaning Deep cleaning of rooms, kitchens and
bathrooms
cleaning.png
4 Appliance
Repair
AC, refrigerator, washing machine and oven
repair
appliance.png
5 Carpentry Furniture repair, doors, shelves and fittings carpentry.png
6 Painting Interior and exterior wall painting and touchupspainting.png
7 Home Tutoring One-to-one tutoring at home for school
students
tutoring.png
8 Home
Healthcare
Basic nursing assistance and elderly care visits healthcare.png
9 Moving Services Packing, loading and shifting household items moving.png
Difficulty Multiplier
Basic 1.0
Medium 1.25
Page 7 of 30

6.2 Proposed hourly rates
6.3 Additional work options (demo prices)
One shared list keeps the JSON simple; each service may use all of them.
Difficulty Multiplier
Complex 1.5
Service Demo hourly rate (Rs.)
Plumbing 800
Electrical 900
Home Cleaning 600
Appliance Repair 1,000
Carpentry 900
Painting 700
Home Tutoring 1,000
Home Healthcare 1,500
Moving Services 1,200
Option Demo price (Rs.)
Urgent / same-day service 500
Extra helper 600
Customer-requested materials pickup 300
Special tools or equipment 400
Post-work cleanup 250
Page 8 of 30

6.4 Travel charges (distance bands, demo)
Band rule: use the first band whose upper limit is greater than or equal to the distance.
6.5 Worked example
Plumbing, Medium, 2 hours, customer in Gulshan-e-Iqbal (3 km from HUB01), extra: Urgent
Service.
Labour = 800 × 2 × 1.25 = Rs. 2,000
Travel (3 km, band 1) = Rs. 150
Extra = Rs. 500
Total = Rs. 2,650
base_price in bookings.json stores the labour cost (Rs. 2,000).
6.6 Rules and edge cases
Hours: whole or half hours from 1 to 8; anything else is rejected.
Rounding: round the final total to the nearest whole rupee.
Unknown service, area, difficulty or extra option: the calculator returns an error
message instead of a price.
The price is calculated again on the server side at confirmation time; the number
shown in the browser is never trusted.
Dependencies: Calculator needs the service (rate), the hub result (distance), and the
difficulty table.
Distance from hub Travel charge (Rs.)
0 – 3 km 150
Above 3 – 6 km 300
Above 6 – 10 km 500
Above 10 km 800
Page 9 of 30

7. Multiple Hub Assignment Logic
7.1 Hubs and area mapping (proposed)
7.2 Demo distances (fictional configuration, not measured)
7.3 How it works
1. Customer selects an area (dropdown built from hubs.json, so there is one source of
truth).
Hub ID Hub name Assigned areas
HUB01 Gulshan Hub Gulshan-e-Iqbal, Johar
HUB02 DHA Hub DHA, Clifton
HUB03 Saddar Hub Saddar, PECHS
HUB04 North Karachi Hub North Nazimabad, Federal B Area
HUB05 Malir Hub Malir, Korangi
Area Hub Distance (km) Travel band
Gulshan-e-Iqbal HUB01 3 Rs. 150
Johar HUB01 5 Rs. 300
DHA HUB02 4 Rs. 300
Clifton HUB02 6 Rs. 300
Saddar HUB03 2 Rs. 150
PECHS HUB03 4 Rs. 300
North Nazimabad HUB04 5 Rs. 300
Federal B Area HUB04 7 Rs. 500
Malir HUB05 6 Rs. 300
Korangi HUB05 9 Rs. 500
Page 10 of 30

2. hubs.py looks the area up in the hubs data and returns a ServiceHub with hub ID,
name and the demo distance for that area.
3. The calculator turns the distance into travel charges with the distance bands.
4. The booking stores hub_id , hub_name and distance_km as a snapshot, so later
config changes do not rewrite history.
No Google Maps or any external service is used. If an area is not in the mapping, the form
shows an error and booking is blocked.
8. Booking Lifecycle
Rules.
Allowed transitions: Pending → Completed, Pending → Cancelled. Completed and
Cancelled bookings are final.
Cancel more than 2 hours before the appointment → fee Rs. 0. Within 2 hours → fee =
10% of the booking's total price (this plan interprets service price as the booking's
total_price ; confirm with the team). A cancelled booking cannot be cancelled
again.
Rescheduling: only Pending bookings; new slot must be in the future; price is
unchanged in this demo. Rescheduling inside the 2-hour window is allowed only if the
new slot is valid (a simple, stated demo rule).
Stage What happens Status Fee
Created Booking confirmed, unique ID generated and
saved
Pending 0
Rescheduled Date/time changed while Pending; stays
Pending
Pending 0
Completed Appointment finished; for the demo, status is
set via a documented demo action (a small
admin-style button visible only in demo mode,
or by editing the JSON)
Completed 0
Cancelled Customer cancels before completion Cancelled Rs. 0 or
10%
Page 11 of 30

Booking ID format (proposed): BK-YYYYMMDD-NNNN , where NNNN is one more than
the highest sequence number for that date found in bookings.json. Uniqueness is
checked before saving.
Why the Completed status needs a decision: customers cannot mark their own work
completed, but the dashboard needs a Completed count to be demonstrable.
Recommended: a sidebar demo toggle that marks the oldest Pending booking as
Completed for the presentation.
9. OOP Class Architecture
Design rules: seven plain classes, no inheritance, no design patterns. Each class does one
job. Classes hold data and simple behaviour; the modules/ files are the Streamlit screens
that call them.
9.1 User (models/user.py)
Purpose: represents one customer account.
Attributes: user_id, full_name, email, phone, area, password_hash, created_at.
Methods: to_dict() (for saving to JSON), from_dict(data) (build from JSON),
check_password(plain) (hash the input and compare), static
hash_password(plain) .
Used by: auth.py, profile.py, dashboard.py (greeting), BookingManager (owner
check).
Interaction: DataManager saves/loads it; validation.py checks the input before an
object is created.
9.2 Booking (models/booking.py)
Purpose: represents one booking and its status.
Attributes: all fields of bookings.json (Section 11).
Methods: to_dict() , from_dict() , appointment_datetime() (combine date and
time into one datetime), is_pending() , is_cancelled() .
Used by: BookingManager, booking.py, dashboard.py, cancellation.py.
Interaction: created by BookingManager after PriceCalculator returns the
breakdown.
Page 12 of 30

9.3 Service (models/service.py)
Purpose: represents one household service.
Attributes: service_id, name, description, image, hourly_rate, extra_options.
Methods: from_dict() , get_extra_price(option_name) .
Used by: landing.py, services.py, booking.py, calculator.py.
Interaction: loaded from services.json by DataManager; supplies the hourly rate to
PriceCalculator.
9.4 ServiceHub (models/service_hub.py)
Purpose: represents one hub with its areas, distances and travel bands.
Attributes: hub_id, name, areas (area → distance_km), travel_bands.
Methods: from_dict() , serves_area(area) , get_distance(area) ,
get_travel_charge(distance) .
Used by: hubs.py, calculator.py, booking.py.
Interaction: hubs.py finds the right ServiceHub for an area; PriceCalculator asks it for
the travel charge.
9.5 PriceCalculator (modules/calculator.py)
Purpose: the only place where pricing maths lives.
Attributes: difficulty multipliers ( Basic 1.0, Medium 1.25, Complex 1.5 ).
Methods: calculate(service, hours, difficulty, hub, area, extras) returns a
dictionary: base_price, travel_charges, extra_charges, total_price, or an error
message.
Used by: booking.py (display and confirmation).
Interaction: receives Service and ServiceHub objects; does not touch files or
Streamlit.
9.6 BookingManager (modules/booking.py, shared with cancellation.py)
Purpose: create, list, cancel and reschedule bookings.
Attributes: reference to a DataManager.
Methods: create_booking(user, form_data, price) , generate_booking_id() ,
get_user_bookings(user_id) , get_booking(booking_id, user_id) (ownership
check), cancel_booking(booking_id, user_id) , reschedule_booking(booking_id,
Page 13 of 30

user_id, new_date, new_time) , calculate_cancellation_fee(booking, now) ,
get_stats(user_id) .
Used by: booking.py, dashboard.py, cancellation.py.
Interaction: the only class that changes booking records; uses DataManager to read
and write bookings.json.
Placement note: the class is defined in modules/booking.py; cancellation.py contains
the Streamlit screen and the pure fee function, keeping each file short.
9.7 DataManager (utils/storage.py)
Purpose: safe reading and writing of all JSON files.
Attributes: data folder path.
Methods: load(filename) , save(filename, data) , ensure_files_exist() .
Used by: everything that needs stored data.
Interaction: hides all file handling so no other module opens a file directly.
9.8 Interaction summary
Streamlit page (modules/*.py)
|
v
BookingManager --> PriceCalculator --> Service, ServiceHub
|
v
DataManager --> data/*.json
Pages never talk to JSON directly; they call managers.
Page 14 of 30

10. Complete Folder Structure
SAHULAT/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── assets/ (logo.png, cover.png, favicon.png, services/, icons/)
├── data/ (users.json, bookings.json, services.json, hubs.json)
├── modules/ (auth, landing, dashboard, profile, services, booking,
calculator, hubs, cancellation, validation)
├── models/ (user, booking, service, service_hub)
├── utils/ (storage, helpers, styling)
├── tests/test_cases.md
└── documentation/ (project_plan.md, flowchart.md, pricing_logic.md,
user_guide.md)
The structure is exactly as specified, with no folders added. Optional improvement
(explained before suggesting it): add .streamlit/config.toml to set the theme
colours and font; without it, the colours still work through CSS in styling.py, so this is a
nicety, not a requirement.
File Explanation
app.py Entry point. Sets page config, loads CSS, initialises
session state, shows sidebar or top nav, calls the
correct page.
requirements.txt Lists streamlit (plus nothing else needed;
hashing uses Python's built-in hashlib ).
README.md What the project is, how to run it, demo accounts,
disclaimer about fictional data.
.gitignore Ignores __pycache__/ , virtual environment, and
optionally data/users.json and bookings.json so
real test data is not committed.
assets/logo.png, cover.png,
favicon.png
Brand logo, hero image, browser tab icon.
assets/services/ Nine service images (rectangular, same ratio).
Page 15 of 30

File Explanation
assets/icons/ Small icons for cards and nav (optional).
data/users.json Customer accounts.
data/bookings.json All bookings.
data/services.json Nine services, rates, extra-work options.
data/hubs.json Hubs, areas, distances, travel bands.
modules/auth.py Signup, login, logout screens and session
handling.
modules/landing.py Landing page.
modules/dashboard.py Dashboard page.
modules/profile.py Profile page.
modules/services.py Services page.
modules/booking.py New Booking and My Bookings screens;
BookingManager class.
modules/calculator.py PriceCalculator class.
modules/hubs.py Area-to-hub lookup functions.
modules/cancellation.py Cancel and reschedule logic and screens, fee
function.
modules/validation.py All input-check functions.
models/*.py The four data classes (User, Booking, Service,
ServiceHub).
utils/storage.py DataManager class.
utils/helpers.py Small shared functions: format currency, format
date, new IDs, date/time conversions.
utils/styling.py CSS string and function that injects it.
tests/test_cases.md Written test cases (Section 15).
documentation/* Project plan, flowcharts, pricing logic, user guide.
Page 16 of 30

11. JSON Data Schemas
All values are demonstration examples.
users.json (a list)
[
{
"user_id": "U0001",
"full_name": "Ayesha Khan",
"email": "ayesha@example.com",
"phone": "03001234567",
"area": "Gulshan-e-Iqbal",
"password_hash": "<salt>$<sha256 hex>",
"created_at": "2026-12-05T10:30:00"
}
]
bookings.json (a list)
[
{
"booking_id": "BK-20261206-0001",
"user_id": "U0001",
"service": "Plumbing",
"area": "Gulshan-e-Iqbal",
"hub_id": "HUB01",
"hub_name": "Gulshan Hub",
"distance_km": 3,
"difficulty": "Medium",
"estimated_hours": 2,
"base_price": 2000,
"travel_charges": 150,
"extra_charges": 500,
"total_price": 2650,
"appointment_date": "2026-12-06",
"appointment_time": "11:00",
"status": "Pending",
"cancellation_fee": 0,
"created_at": "2026-12-05T10:45:00"
}
]
Page 17 of 30

The two fields description and extras list are useful extras; keep them as optional fields
work_description and extra_options so the My Bookings details view can show them.
services.json
{
"disclaimer": "Hypothetical demo rates",
"extra_options": {"Urgent Service": 500, "Extra Helper": 600, "Materials
Pickup": 300, "Special Equipment": 400, "Post-work Cleanup": 250},
"services": [
{"service_id": "S01", "name": "Plumbing", "description": "Leak repair,
tap and pipe fitting", "image": "assets/services/plumbing.png",
"hourly_rate": 800}
]
}
hubs.json
{
"disclaimer": "Fictional demo distances and charges",
"travel_bands": [
{"max_km": 3, "charge": 150}, {"max_km": 6, "charge": 300},
{"max_km": 10, "charge": 500}, {"max_km": 999, "charge": 800}
],
"hubs": [
{"hub_id": "HUB01", "name": "Gulshan Hub", "areas": {"Gulshan-e-Iqbal":
3, "Johar": 5}}
]
}
11.1 Relationships
users.user_id 1 → many bookings.user_id.
bookings.service matches a services.json name; hub_id matches a hub in hubs.json.
Hub, distance and prices are copied into the booking, so later edits to config do not
change past bookings.
A user's area should be one of the areas in hubs.json.
Page 18 of 30

11.2 Safe read and update
1. DataManager.load() checks the file exists; if missing, it creates it with a default
(empty list, or the default services/hubs).
2. Parse with try/except; on corrupted JSON, copy the bad file to a .bak name, start
with the default, and show a warning.
3. To update: load whole file → change in memory → write to a temporary file → replace
the original (prevents half-written files).
4. Always use UTF-8, indent=2 for readability.
5. Never store plaintext passwords (Section 16).
12. Module Responsibilities
File Does Does not
app.py Routing, session init, layout shell Business logic
auth.py Signup, login, logout screens; calls
validation and User
Write files directly
validation.py Return (True, "") or (False, message) for
each rule
Show UI
landing.py,
services.py
Render content from services.json Change data
booking.py Booking form, summary, My Bookings,
BookingManager
Compute prices (asks
calculator)
calculator.py PriceCalculator Read files
hubs.py Find hub by area Price maths
cancellation.py Fee calculation, cancel and reschedule
screens
Create bookings
dashboard.py Stats, recent bookings, featured
services
Modify bookings
profile.py Show user details and logout Edit data
helpers.py Formatting, ID helpers Streamlit pages
Page 19 of 30

13. Validation and Error Handling
Every validator returns a clear message; pages show it with st.error and do not
proceed. All file operations are wrapped in try/except in one place (DataManager), so
pages stay simple.
File Does Does not
styling.py CSS Logic
storage.py JSON load/save safely Validation
Case Rule Message idea Where
Empty fields Strip spaces; reject blank Please fill in all fields. validation.py
Email Pattern like
name@domain.tld, lowercased
Enter a valid email
address.
validation.py
Phone Pakistani mobile: 11 digits
starting 03 (or +92 form)
Enter a valid phone,
e.g. 03001234567.
validation.py
Duplicate
account
Email already in users.json An account with this
email already exists.
auth.py
Password Minimum 8 characters;
confirm must match
Passwords do not
match.
validation.py
Invalid service Must exist in services.json Please choose a valid
service.
booking.py
Invalid area Must exist in hubs.json Please choose a valid
area.
hubs.py
Invalid hours Number from 1 to 8 Hours must be
between 1 and 8.
validation.py
Work description Required, 10–500
characters
Describe the work
needed.
validation.py
Past appointment Date-time must be later
than now (optionally at
least 2 hours ahead)
Choose a future
time.
validation.py
Page 20 of 30

13A. UI/UX Design System and Streamlit Styling
Palette (exact): Primary Navy #101F3C , Secondary Blue #1E3A5F , Background #F4F6FA ,
Gold Accent #D8B56D , White #FFFFFF .
Typography: Poppins loaded through a Google Fonts @import inside the CSS; fall back to
any clean sans-serif if offline.
How to implement in Streamlit (simple version):
Case Rule Message idea Where
Invalid date/time Must be real and
parseable; allowed hours
09:00–20:00 (demo)
Invalid date or time. validation.py
Missing JSON Recreate with defaults (silent, logged) storage.py
Corrupted JSON Backup then reset, warn Data file was
damaged and has
been reset.
storage.py
File read/write
error
Catch and report Could not save.
Please try again.
storage.py
Unauthorized
booking access
Booking's user_id must
equal session user_id
You cannot access
this booking.
BookingManager
Not logged in Protected page without
session
Please log in first. app.py
Element Colour use
Page background #F4F6FA
Navigation bar, sidebar, footer #101F3C with white text
Headings #101F3C
Secondary buttons, card borders #1E3A5F
Primary buttons, highlights, price total #D8B56D (navy text)
Cards #FFFFFF with soft shadow
Page 21 of 30

1. utils/styling.py holds one CSS string and a function that injects it with
st.markdown(css, unsafe_allow_html=True) .
2. app.py calls that function once at start, after st.set_page_config(page_title,
page_icon=favicon, layout="wide") .
3. Style three things only: buttons, cards (a CSS class used by small HTML blocks), and
the sidebar. Avoid fighting Streamlit's internals beyond that.
4. Dashboard cards: st.columns(4) gives one row on desktop and stacks on phones
automatically.
5. Service cards: st.image(path, use_container_width=True) with all images
cropped to the same rectangular ratio beforehand, so cards align.
6. Optional .streamlit/config.toml with primaryColor , backgroundColor ,
secondaryBackgroundColor , textColor , font for consistent widget colours.
7. No animations; spacing via CSS padding/margin; moderate image use (hero, service
cards, logo only).
14. Flowcharts
These go into documentation/flowchart.md as Mermaid blocks.
1. Overall application workflow
flowchart TD
A[Open app] --> B[Landing page]
B --> C{Logged in?}
C -- No --> D[Signup or Login]
D --> E{Valid?}
E -- No --> D
E -- Yes --> F[Dashboard]
C -- Yes --> F
F --> G[Services]
F --> H[New Booking]
F --> I[My Bookings]
F --> J[Profile]
H --> I
I --> K[Cancel or Reschedule]
J --> L[Logout]
L --> B
2. Signup and login
Page 22 of 30

flowchart TD
S[Signup form] --> V1{All fields valid?}
V1 -- No --> S
V1 -- Yes --> V2{Email already used?}
V2 -- Yes --> S
V2 -- No --> H[Hash password]
H --> SAVE[Save to users.json]
SAVE --> L[Login form]
L --> F{Email found and hash matches?}
F -- No --> L
F -- Yes --> SES[Store user_id in session]
SES --> D[Dashboard]
3. Booking and pricing
flowchart TD
A[Select service] --> B[Select area]
B --> C[Hub and distance found]
C --> D[Enter description, difficulty, hours, extras]
D --> E{Inputs valid?}
E -- No --> D
E -- Yes --> F[Calculate labour, travel, extras]
F --> G[Show breakdown]
G --> H[Pick date and time]
H --> I{Future slot?}
I -- No --> H
I -- Yes --> J[Confirm booking]
J --> K[Recalculate price, create booking ID]
K --> L[Save to bookings.json, status Pending]
4. Automatic service hub assignment
flowchart TD
A[Customer selects area] --> B{Area in hubs.json?}
B -- No --> E[Show error, block booking]
B -- Yes --> C[Find hub that serves area]
C --> D[Read demo distance]
D --> F[Match distance band]
F --> G[Travel charge]
G --> H[Save hub_id, hub_name, distance_km in booking]
5. Cancellation and rescheduling
Page 23 of 30

flowchart TD
A[My Bookings] --> B{Booking belongs to user?}
B -- No --> X[Access denied]
B -- Yes --> C{Status Pending?}
C -- No --> Y[Action not allowed]
C -- Yes --> D{Cancel or Reschedule}
D -- Cancel --> E{More than 2 hours before?}
E -- Yes --> F[Fee Rs. 0]
E -- No --> G[Fee 10 percent of total]
F --> H[Confirm, status Cancelled, save]
G --> H
D -- Reschedule --> I[Pick new date and time]
I --> J{Future and valid?}
J -- No --> I
J -- Yes --> K[Update booking, save]
15. Testing Plan
Tests are manual and written in tests/test_cases.md. Fill the Actual result and Pass/Fail
columns during testing.
15.1 Required test cases
Field TC-01 Normal case TC-02 Invalid input TC-03 Edge case
Scenario Valid booking created Empty or incorrect
input
Cancellation within two
hours
Input Logged-in user;
Plumbing; Gulshan-eIqbal; description
"Leaking kitchen tap";
Medium; 2 hours; extra
Urgent Service;
tomorrow 11:00
Booking with empty
description, hours = 0,
past date; also signup
with email "abc" and
phone "123"
Pending booking total Rs.
2,650 whose
appointment is 90
minutes from now; click
Cancel and confirm
Page 24 of 30

Field TC-01 Normal case TC-02 Invalid input TC-03 Edge case
Expected
result
Hub HUB01 / 3 km;
labour 2,000, travel 150,
extra 500, total 2,650;
unique ID; status
Pending; record in
bookings.json
Each error shown;
nothing saved; app
does not crash
Fee shown before
confirming = Rs. 265;
status Cancelled;
cancellation_fee 265;
second cancel attempt
rejected
Actual
result
______ ______ ______
Pass/Fail ______ ______ ______
Page 25 of 30

15.2 Additional test cases (summary)
16. Security Considerations
This is a demo; the goal is sensible basics, not production security.
ID Scenario Input Expected
TC04Duplicate email Signup with an existing email Rejected with duplicate
message
TC05Login Wrong password, then correct
password
Error first; dashboard on
success; logout clears session
TC06Dashboard stats User with 3 Pending, 1
Completed, 1 Cancelled
Cards show 5, 3, 1, 1 and
update after a new booking
TC07Hub mapping Select each of the 10 areas Correct hub and distance per
Section 7
TC08Complex pricing Appliance Repair, Complex, 3
h, Korangi, no extras
1,000×3×1.5 = 4,500 + 500
travel = 5,000
TC09Unauthorized
access
Try to open another user's
booking ID
Access denied
TC10Double
cancellation
Cancel an already cancelled
booking
Rejected
TC11Reschedule New slot in the past, then a
valid slot
Rejected, then updated
TC12Corrupted JSON Break bookings.json by hand Warning, backup file created,
app keeps running
Topic Plan
Password hashing Use Python's built-in hashlib . Preferred:
hashlib.pbkdf2_hmac with SHA-256, random salt
per user, stored together as salt$hash . Simpler
fallback: salted SHA-256. Never store or log
plaintext passwords.
Page 26 of 30

17. Six-Hour Development Schedule
Topic Plan
Session st.session_state['user_id'] set at login and
removed at logout; every protected page checks it
first. Streamlit sessions end when the browser
tab/session ends, which is acceptable for a demo.
Authorization Bookings are always fetched by both booking_id
and session user_id.
Input handling Strip and validate every input; never build file paths
from user input.
HTML injection Avoid unsafe_allow_html for user-entered text
(work description, names); use it only for trusted
CSS/HTML written by the developer.
Data files users.json holds personal data; keep it out of public
repos through .gitignore; use fake data in demos.
Generic login error Say "Invalid email or password" without revealing
which one was wrong.
Known limits No rate limiting, no email verification, no password
reset. State these honestly in the README.
Time Block Tasks Done when
10:15–
11:00
Setup and landing
page
Create folders,
requirements.txt, app.py
with page routing, JSON
files with default data,
landing page layout
App runs and landing
page shows with
working buttons
11:00–
12:00
Authentication and
storage
DataManager, validation
functions, User class,
signup, login, logout,
hashing
Can sign up, log in, log
out; duplicate email
blocked
Page 27 of 30

The 12:00–13:15 block is the longest because it is the core. If time runs short, shorten
styling, not booking.
18. Hackathon Deliverables
1. Working Streamlit app with all pages in Section 4.
2. Seeded JSON data: nine services, five hubs, optional demo users (marked fictional).
3. README.md (setup, run command, demo accounts, disclaimer about demo data).
4. documentation/project_plan.md (this plan), flowchart.md, pricing_logic.md,
user_guide.md.
5. tests/test_cases.md with filled results.
6. A three-to-five minute demo script: landing → signup → booking with price → My
Bookings → late cancellation fee → dashboard.
7. Screenshots of key pages for the presentation.
Time Block Tasks Done when
12:00–
13:15
Services and booking services.json, Service class,
Services page, booking
form steps 1–6 and 10–12,
BookingManager
create/list, booking ID
A booking can be saved
13:15–
14:00
Pricing and hub
assignment
hubs.json, ServiceHub,
hubs.py, PriceCalculator,
breakdown display
Price matches the
worked example
14:00–
14:45
Dashboard,
cancellation,
rescheduling
Stats cards, recent
bookings, My Bookings,
cancel with fee, reschedule
TC-03 and TC-06 pass
14:45–
15:30
Styling, images and
validation
CSS, palette, fonts, images,
remaining validations, error
handling
Visual consistency and
no crashes on bad input
15:30–
16:15
Testing,
documentation and
demo
Run TC-01 to TC-12, fill
results, README,
flowchart.md, rehearse
demo
Demo script runs end to
end
Page 28 of 30

19. Implementation Priority
Rule: never start a lower priority before the higher one works end to end.
20. Potential Risks and Solutions
Priority Must have (core) Items
P1 Yes DataManager, validation, signup/login/session
P1 Yes Services data, hubs data, PriceCalculator, New
Booking, booking save
P1 Yes My Bookings list and details
P2 Yes Cancellation with fee, rescheduling, dashboard
stats
P3 Should Landing page content, services page polish, profile
page
P4 Nice Palette and Poppins polish, icons, extra images,
README polish
Risk Why it matters Solution
Streamlit reruns the script
on every click
Form values and login
can be lost
Keep state in st.session_state ;
use st.form or clear key names
Beginner time overrun Six hours is tight Follow priorities; cut styling first;
keep classes tiny
JSON corruption or
concurrent writes
Lost bookings Atomic write, backup on corruption,
single-user demo
Duplicate booking IDs Confusing records Generate from the highest existing
sequence and verify before saving
Date and time bugs Wrong cancellation
fees
Combine into one datetime object;
test TC-03 and TC-11 early
Page navigation confusion Broken flow One page variable in session state,
one routing function in app.py
Page 29 of 30

End of plan. Next step for the developer: read Sections 9 to 13 once more, then start with
DataManager and validation before any page.
Risk Why it matters Solution
Missing images Broken look Fallback placeholder and checked
paths
Presenting fake data as
real
Misleading judges Disclaimers in the UI footer,
README and services page
Completed status has no
natural trigger
Dashboard looks
empty
Demo toggle or seeded sample data,
documented openly
Password weakness in
demo
Security question from
judges
Explain hashing and list known limits
honestly
Open decisions to confirm Prevent rework (1) Cancellation fee base is
total_price. (2) Rescheduling keeps
the same price. (3) Hours allowed 1–
8 in half-hour steps. (4) Completed
is set by a demo action.
Page 30 of 30