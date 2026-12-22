# Module 4, slide 48: raise in a @property setter (Module 2)
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price          # runs the setter below

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Price cannot be negative.")
        self._price = value


try:
    soap = Product("Bath Soap", -28.50)
except ValueError as e:
    print("Not saved:", e)
