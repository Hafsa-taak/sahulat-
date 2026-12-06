class Service:
    def __init__(self, service_id, name, description, image, hourly_rate, extra_options):
        self.service_id = service_id
        self.name = name
        self.description = description
        self.image = image
        self.hourly_rate = hourly_rate
        self.extra_options = extra_options  # {"Urgent Service": 500, ...}

    @classmethod
    def from_dict(cls, d, extra_options=None):
        return cls(d.get("service_id", ""), d.get("name", ""), d.get("description", ""),
                   d.get("image", ""), d.get("hourly_rate", 0),
                   d.get("extra_options", extra_options or {}))

    def get_extra_price(self, option_name):
        """Price of an extra-work option, or None if it does not exist."""
        return self.extra_options.get(option_name)
