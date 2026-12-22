# Module 3, slide 46: A Jeepney that has a Driver
class Driver:
    def __init__(self, name, license_no):
        self.name = name
        self.license_no = license_no


class Jeepney:
    def __init__(self, route, driver):
        self.route = route
        self.driver = driver        # a Jeepney HAS a Driver


mang_jose = Driver("Mang Jose", "N01-23-456789")
jeep = Jeepney("Cubao - Quiapo", mang_jose)
print(jeep.route)
print(jeep.driver.name)
print(isinstance(jeep, Driver))
