# Module 3, slide 52: Mixin on the wrong side: the discount never runs (fixed)
class Jeepney:
    def fare(self, km):
        return 13.00 + 1.80 * max(0, km - 4)


class SeniorDiscountMixin:
    def fare(self, km):
        return round(super().fare(km) * 0.80, 2)


class SeniorJeepney(SeniorDiscountMixin, Jeepney):
    pass


print(SeniorJeepney().fare(10))
