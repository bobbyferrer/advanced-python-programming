# Module 3, slide 35: The child forgot to override fare() (wrong on purpose)
class Ride:
    def fare(self, km):
        raise NotImplementedError


class Tricycle(Ride):
    def price(self, km):
        return 30.00 + 10.00 * km


print(Tricycle().fare(2))
