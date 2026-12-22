# Module 3, slide 27: Passing self to super().__init__() (wrong on purpose)
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class PerishableProduct(Product):
    def __init__(self, name, price, expiry):
        super().__init__(self, name, price)
        self.expiry = expiry


milk = PerishableProduct("Fresh Milk", 95, "Dec 20")
