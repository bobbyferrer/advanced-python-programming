# Module 1, slide 64: Write __str__ so print() shows a friendly label
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} - ₱{self.price:,.2f}"


egg = Product("Egg", 9.00)
rice = Product("Dinorado Rice (25 kg)", 1450.00)

print(egg)
print(rice)
print("Item: " + str(egg))
