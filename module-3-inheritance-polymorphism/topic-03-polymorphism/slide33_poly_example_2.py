# Module 3, slide 33: Duck typing: no parent needed, just the same method
class Jeepney:
    def fare(self, km):
        return 13.00 + 1.80 * max(0, km - 4)


class Bangka:              # a boat, no parent class
    def fare(self, km):
        return 50.00


def total_fare(rides, km):
    return sum(r.fare(km) for r in rides)


trip = [Jeepney(), Bangka(), Jeepney()]
print(f"₱{total_fare(trip, 6):.2f}")
