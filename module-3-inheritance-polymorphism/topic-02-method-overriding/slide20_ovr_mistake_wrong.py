# Module 3, slide 20: A typo in the method name: no error, wrong answer (wrong on purpose)
class Ride:
    def fare(self, km):
        return 13.00


class Jeepney(Ride):
    def fair(self, km):
        return 13.00 + 1.80 * max(0, km - 4)


print(Jeepney().fare(10))
