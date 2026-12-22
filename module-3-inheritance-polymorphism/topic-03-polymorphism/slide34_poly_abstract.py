# Module 3, slide 34: A parent that says “every child must define fare()”
class Ride:
    def fare(self, km):
        raise NotImplementedError("Child must define fare()")

    def receipt(self, km):
        name = type(self).__name__
        return f"{name}: ₱{self.fare(km):.2f}"


class Jeepney(Ride):
    def fare(self, km):
        return 13.00 + 1.80 * max(0, km - 4)


class Bus(Ride):
    def fare(self, km):
        return 15.00 + 2.65 * max(0, km - 5)


for r in [Jeepney(), Bus()]:
    print(r.receipt(12))
