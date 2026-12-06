"""Area -> hub lookup. No price maths here."""
from models.service_hub import ServiceHub


def load_hubs(dm):
    data = dm.load("hubs.json")
    bands = data.get("travel_bands", [])
    return [ServiceHub.from_dict(h, bands) for h in data.get("hubs", [])]


def find_hub_for_area(area, hubs):
    for hub in hubs:
        if hub.serves_area(area):
            return hub
    return None


def get_all_areas(hubs):
    return [area for hub in hubs for area in hub.areas]
