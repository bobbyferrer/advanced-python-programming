# Module 3, slide 48: Ride as an abstract class
from abc import ABC, abstractmethod


class Ride(ABC):
    @abstractmethod
    def fare(self, km):
        """Every child must define this."""


class Jeepney(Ride):
    def fare(self, km):
        return 13.00 + 1.80 * max(0, km - 4)


print(Jeepney().fare(10))
ride = Ride()
