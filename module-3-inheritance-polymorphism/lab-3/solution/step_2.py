class Ride:
    def __init__(self, route):
        self.route = route

    def fare(self, km):
        raise NotImplementedError("Child must define fare()")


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


jeep = Jeepney("Cubao - Quiapo")
bus = Bus("Alabang - Lawton", aircon=True)
print(f"Jeepney 10 km: ₱{jeep.fare(10):.2f}")
print(f"Bus 10 km: ₱{bus.fare(10):.2f}")
print(bus.route, bus.aircon)
