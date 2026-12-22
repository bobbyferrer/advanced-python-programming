# Module 3, slide 51: A senior-discount mixin for any fare
class Jeepney:
    def fare(self, km):
        return 13.00 + 1.80 * max(0, km - 4)


class SeniorDiscountMixin:
    def fare(self, km):
        regular = super().fare(km)  # the next class in line
        return round(regular * 0.80, 2)


class SeniorJeepney(SeniorDiscountMixin, Jeepney):
    pass


print(Jeepney().fare(10))
print(SeniorJeepney().fare(10))
print([c.__name__ for c in SeniorJeepney.__mro__])
