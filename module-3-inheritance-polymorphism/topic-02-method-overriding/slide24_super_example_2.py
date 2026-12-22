# Module 3, slide 24: Extend __str__: the parent’s text plus the expiry
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} - ₱{self.price:.2f}"


class PerishableProduct(Product):
    def __init__(self, name, price, expiry):
        super().__init__(name, price)
        self.expiry = expiry

    def __str__(self):
        basic = super().__str__()
        return f"{basic} (use by {self.expiry})"


print(PerishableProduct("Fresh Milk", 95, "Dec 20"))
