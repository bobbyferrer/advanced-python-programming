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


class Tricycle(Ride):
    def fare(self, km):
        return 30.00 + 10.00 * km


class Bus(Ride):
    def __init__(self, route, aircon=False):
        super().__init__(route)      # Ride saves the route
        self.aircon = aircon         # Bus adds its own attribute

    def fare(self, km):
        base = 18.00 if self.aircon else 15.00
        return base + 2.65 * max(0, km - 5)

    def __str__(self):
        text = super().__str__()     # reuse Ride's __str__
        if self.aircon:
            text = text + " (aircon)"
        return text


rides = [
    Jeepney("Cubao - Quiapo"),
    Tricycle("Palengke - Purok 5"),
    Bus("Alabang - Lawton"),
    Bus("Baclaran - Fairview", aircon=True),
]

print("Fares for 5 km:")
for ride in rides:
    print(f"  {ride}: ₱{ride.fare(5):.2f}")

bus = rides[3]
print(isinstance(bus, Bus), isinstance(bus, Ride))
print(isinstance(bus, Jeepney))

# Ride("Test route").fare(5)  # Step 4 test, commented out


class FareCard:
    def __init__(self, owner, balance):
        self.owner = owner
        self._balance = balance      # protected: for this class and its children
        self.__pin = "1234"          # private: Python renames it

    @property
    def balance(self):               # read-only from outside
        return self._balance

    def pay(self, ride, km):
        self._balance = self._balance - ride.fare(km)


print("--- Member visibility ---")
card = FareCard("Juan", 100.00)
card.pay(Jeepney("Cubao - Quiapo"), 6)
print(f"Balance: ₱{card.balance:,.2f}")
print(hasattr(card, "__pin"))
print(card._FareCard__pin)
