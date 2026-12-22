# Module 3, slide 18: A jeepney computes its own fare
class Ride:
    def fare(self, km):
        return 13.00


class Jeepney(Ride):
    def fare(self, km):
        extra_km = max(0, km - 4)
        return 13.00 + 1.80 * extra_km


ride = Ride()
jeep = Jeepney()
print(ride.fare(10))
print(jeep.fare(3))
print(jeep.fare(10))
