"""PriceCalculator: the only place with pricing maths. Reads no files, uses no Streamlit."""
from utils.helpers import round_rupees


class PriceCalculator:
    MULTIPLIERS = {"Basic": 1.0, "Medium": 1.25, "Complex": 1.5}

    def calculate(self, service, hours, difficulty, hub, area, extras=None):
        """Return a breakdown dict, or {"error": message}."""
        if service is None:
            return {"error": "Please choose a valid service."}
        if difficulty not in self.MULTIPLIERS:
            return {"error": "Please choose a valid difficulty."}
        try:
            hours = float(hours)
        except (TypeError, ValueError):
            return {"error": "Hours must be between 1 and 8."}
        if not 1 <= hours <= 8 or (hours * 2) % 1 != 0:
            return {"error": "Hours must be between 1 and 8 (whole or half hours)."}
        if hub is None or not hub.serves_area(area):
            return {"error": "Please choose a valid area."}

        extra_total = 0
        for name in (extras or []):
            price = service.get_extra_price(name)
            if price is None:
                return {"error": f"Unknown extra option: {name}."}
            extra_total += price

        labour = service.hourly_rate * hours * self.MULTIPLIERS[difficulty]
        distance = hub.get_distance(area)
        travel = hub.get_travel_charge(distance)
        total = round_rupees(labour + travel + extra_total)
        return {
            "base_price": round_rupees(labour),
            "travel_charges": travel,
            "extra_charges": extra_total,
            "total_price": total,
            "distance_km": distance,
            "hub_id": hub.hub_id,
            "hub_name": hub.name,
            "multiplier": self.MULTIPLIERS[difficulty],
        }
