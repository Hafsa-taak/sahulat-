"""DataManager: the only place that opens JSON files (Plan section 9.7 and 11.2)."""
import copy
import json
import os
from pathlib import Path

DISCLAIMER = "Hypothetical hackathon demo values, not real market or logistics data."

DEFAULT_SERVICES = {
    "disclaimer": "Hypothetical demo rates",
    "extra_options": {
        "Urgent Service": 500,
        "Extra Helper": 600,
        "Materials Pickup": 300,
        "Special Equipment": 400,
        "Post-work Cleanup": 250,
    },
    "services": [
        {"service_id": "S01", "name": "Plumbing", "description": "Leak repair, tap and pipe fitting, drain unblocking", "image": "assets/services/plumbing.png", "hourly_rate": 800},
        {"service_id": "S02", "name": "Electrical", "description": "Wiring faults, switches, fans and lighting installation", "image": "assets/services/electrical.png", "hourly_rate": 900},
        {"service_id": "S03", "name": "Home Cleaning", "description": "Deep cleaning of rooms, kitchens and bathrooms", "image": "assets/services/cleaning.png", "hourly_rate": 600},
        {"service_id": "S04", "name": "Appliance Repair", "description": "AC, refrigerator, washing machine and oven repair", "image": "assets/services/appliance.png", "hourly_rate": 1000},
        {"service_id": "S05", "name": "Carpentry", "description": "Furniture repair, doors, shelves and fittings", "image": "assets/services/carpentry.png", "hourly_rate": 900},
        {"service_id": "S06", "name": "Painting", "description": "Interior and exterior wall painting and touch-ups", "image": "assets/services/painting.png", "hourly_rate": 700},
        {"service_id": "S07", "name": "Home Tutoring", "description": "One-to-one tutoring at home for school students", "image": "assets/services/tutoring.png", "hourly_rate": 1000},
        {"service_id": "S08", "name": "Home Healthcare", "description": "Basic nursing assistance and elderly care visits", "image": "assets/services/healthcare.png", "hourly_rate": 1500},
        {"service_id": "S09", "name": "Moving Services", "description": "Packing, loading and shifting household items", "image": "assets/services/moving.png", "hourly_rate": 1200},
    ],
}

DEFAULT_HUBS = {
    "disclaimer": "Fictional demo distances and charges",
    "travel_bands": [
        {"max_km": 3, "charge": 150},
        {"max_km": 6, "charge": 300},
        {"max_km": 10, "charge": 500},
        {"max_km": 999, "charge": 800},
    ],
    "hubs": [
        {"hub_id": "HUB01", "name": "Gulshan Hub", "areas": {"Gulshan-e-Iqbal": 3, "Johar": 5}},
        {"hub_id": "HUB02", "name": "DHA Hub", "areas": {"DHA": 4, "Clifton": 6}},
        {"hub_id": "HUB03", "name": "Saddar Hub", "areas": {"Saddar": 2, "PECHS": 4}},
        {"hub_id": "HUB04", "name": "North Karachi Hub", "areas": {"North Nazimabad": 5, "Federal B Area": 7}},
        {"hub_id": "HUB05", "name": "Malir Hub", "areas": {"Malir": 6, "Korangi": 9}},
    ],
}

DEFAULTS = {
    "users.json": [],
    "bookings.json": [],
    "services.json": DEFAULT_SERVICES,
    "hubs.json": DEFAULT_HUBS,
}


class DataManager:
    def __init__(self, data_folder=None):
        base = Path(__file__).resolve().parent.parent / "data"
        self.folder = Path(data_folder) if data_folder else base
        self.warnings = []

    def _default(self, filename):
        return copy.deepcopy(DEFAULTS.get(filename, []))

    def _write(self, path, data):
        tmp = path.with_suffix(path.suffix + ".tmp")
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        os.replace(tmp, path)  # atomic replace: no half-written files

    def ensure_files_exist(self):
        try:
            self.folder.mkdir(parents=True, exist_ok=True)
            for name in DEFAULTS:
                path = self.folder / name
                if not path.exists():
                    self._write(path, self._default(name))
        except OSError:
            self.warnings.append("Could not prepare the data folder.")

    def load(self, filename):
        path = self.folder / filename
        try:
            if not path.exists():
                self._write(path, self._default(filename))  # silent recreate
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, UnicodeDecodeError):
            try:
                os.replace(path, path.with_suffix(path.suffix + ".bak"))
                self._write(path, self._default(filename))
            except OSError:
                pass
            self.warnings.append(f"Data file {filename} was damaged and has been reset (backup saved as .bak).")
            return self._default(filename)
        except OSError:
            self.warnings.append(f"Could not read {filename}. Please try again.")
            return self._default(filename)

    def save(self, filename, data):
        try:
            self.folder.mkdir(parents=True, exist_ok=True)
            self._write(self.folder / filename, data)
            return True
        except (OSError, TypeError):
            self.warnings.append("Could not save. Please try again.")
            return False
