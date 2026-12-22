# Module 2, slide 65: A price setter that refuses zero
class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price          # uses the setter

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value <= 0:
            raise ValueError("Price must be more than zero")
        self._price = value


adobo = MenuItem("Chicken Adobo", 85.00)
print(adobo.price)
adobo.price = 0
