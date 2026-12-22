class Ride:
    def __init__(self, route):
        self.route = route

    def fare(self, km):
        raise NotImplementedError("Child must define fare()")

    def __str__(self):
        return f"{type(self).__name__} [{self.route}]"


class Jeepney(Ride):
    def fare(self, km):
        return 13.00 + 1.80 * max(0, km - 4)


class Tricycle(Ride):
    def fare(self, km):
        return 30.00 + 10.00 * km


class Bus(Ride):
    def __init__(self, route, aircon=False):
        super().__init__(route)      # Ride saves the route
        self.aircon = aircon         # Bus adds its own attribute

    def fare(self, km):
        base = 18.00 if self.aircon else 15.00
        return base + 2.65 * max(0, km - 5)

    def __str__(self):
        text = super().__str__()     # reuse Ride's __str__
        if self.aircon:
            text = text + " (aircon)"
        return text


jeep = Jeepney("Cubao - Quiapo")
trike = Tricycle("Palengke - Purok 5")
bus = Bus("Alabang - Lawton")
p2p = Bus("Baclaran - Fairview", aircon=True)
print(jeep)
print(trike)
print(bus)
print(p2p)
