class Ride:
    def __init__(self, route):
        self.route = route

    def fare(self, km):
        raise NotImplementedError("Child must define fare()")


ride = Ride("Cubao - Quiapo")
print(ride.route)
