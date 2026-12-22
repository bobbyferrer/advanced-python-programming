# Module 2, slide 30: Jeepney fare: three tools in one class
class Fare:
    BASE = 13.00       # first 4 km (sample rate)
    PER_KM = 1.80      # each km after that

    @staticmethod
    def peso(amount):
        return f"₱{amount:,.2f}"

    @classmethod
    def compute(cls, km):
        extra_km = max(0, km - 4)
        return cls.BASE + extra_km * cls.PER_KM


print(Fare.peso(Fare.compute(3)))
print(Fare.peso(Fare.compute(10)))
