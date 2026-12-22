# Module 3, slide 32: One loop prices three kinds of ride
class Ride:
    def fare(self, km):
        return 13.00


class Jeepney(Ride):
    def fare(self, km):
        return 13.00 + 1.80 * max(0, km - 4)


class Tricycle(Ride):
    def fare(self, km):
        return 30.00 + 10.00 * km


rides = [Ride(), Jeepney(), Tricycle()]
for r in rides:
    name = type(r).__name__
    print(f"{name:<9} ₱{r.fare(5):.2f}")
