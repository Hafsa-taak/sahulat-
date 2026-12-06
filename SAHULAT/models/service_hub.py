class ServiceHub:
    def __init__(self, hub_id, name, areas, travel_bands):
        self.hub_id = hub_id
        self.name = name
        self.areas = areas              # {area: distance_km}
        self.travel_bands = sorted(travel_bands, key=lambda b: b["max_km"])

    @classmethod
    def from_dict(cls, d, travel_bands):
        return cls(d.get("hub_id", ""), d.get("name", ""), d.get("areas", {}), travel_bands)

    def serves_area(self, area):
        return area in self.areas

    def get_distance(self, area):
        return self.areas.get(area)

    def get_travel_charge(self, distance):
        """First band whose upper limit is >= distance."""
        for band in self.travel_bands:
            if distance <= band["max_km"]:
                return band["charge"]
        return self.travel_bands[-1]["charge"] if self.travel_bands else 0
