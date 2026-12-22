# Module 3, slide 49: A typo in the child’s method name (wrong on purpose)
from abc import ABC, abstractmethod


class Ride(ABC):
    @abstractmethod
    def fare(self, km):
        """Every child must define this."""


class Tricycle(Ride):
    def fair(self, km):             # typo!
        return 30.00 + 10.00 * km


trike = Tricycle()
