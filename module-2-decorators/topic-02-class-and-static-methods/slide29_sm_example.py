# Module 2, slide 29: One peso formatter for the whole store
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    @staticmethod
    def peso(amount):
        return f"₱{amount:,.2f}"

    def __str__(self):
        return f"{self.name} - {Product.peso(self.price)}"


rice = Product("Dinorado Rice (25 kg)", 1450.00)
print(rice)
print(Product.peso(99.5))
