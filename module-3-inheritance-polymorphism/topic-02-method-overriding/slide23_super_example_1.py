# Module 3, slide 23: PerishableProduct adds an expiry date
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class PerishableProduct(Product):
    def __init__(self, name, price, expiry):
        super().__init__(name, price)
        self.expiry = expiry


milk = PerishableProduct("Fresh Milk", 95, "Dec 20")
print(milk.name)
print(milk.price)
print(milk.expiry)
