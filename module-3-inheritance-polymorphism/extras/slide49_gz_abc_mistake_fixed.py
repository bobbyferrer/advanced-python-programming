# Module 3, slide 49: A typo in the child’s method name (fixed)
from abc import ABC, abstractmethod


class Ride(ABC):
    @abstractmethod
    def fare(self, km):
        """Every child must define this."""


class Tricycle(Ride):
    def fare(self, km):             # same name as the parent
        return 30.00 + 10.00 * km


trike = Tricycle()
print(trike.fare(2))
