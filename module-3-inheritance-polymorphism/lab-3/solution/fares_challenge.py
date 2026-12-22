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


class StudentJeepney(Jeepney):
    DISCOUNT = 0.20                  # 20% student discount

    def fare(self, km):
        regular = super().fare(km)   # Jeepney's fare rule
        return regular * (1 - StudentJeepney.DISCOUNT)


for ride in [Jeepney("Cubao - Quiapo"), StudentJeepney("Cubao - Quiapo")]:
    print(f"{ride}: ₱{ride.fare(10):.2f}")
print(isinstance(StudentJeepney("UP - Katipunan"), Ride))
