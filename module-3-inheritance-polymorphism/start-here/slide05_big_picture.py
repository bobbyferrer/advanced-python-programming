# Module 3, slide 5: By the end, you will be able to read every line of this
class Product:                    # Topic 1: parent
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} - ₱{self.price:.2f}"


class PerishableProduct(Product): # Topic 1: child
    def __init__(self, name, price, expiry):
        super().__init__(name, price)  # Topic 2
        self.expiry = expiry

    def __str__(self):            # Topic 2: override
        basic = super().__str__()
        return f"{basic} (use by {self.expiry})"


print(PerishableProduct("Fresh Milk", 95, "Dec 20"))
