# Module 3, slide 35: The child forgot to override fare() (fixed)
class Ride:
    def fare(self, km):
        raise NotImplementedError


class Tricycle(Ride):
    def fare(self, km):
        return 30.00 + 10.00 * km


print(Tricycle().fare(2))
