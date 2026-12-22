# Module 2, slide 11: Five ways to create and read a static attribute
class Product:
    VAT_RATE = 0.12          # 1. create in class body

    def __init__(self, name, price):
        self.name = name
        self.price = price

    def with_vat(self):
        return self.price * (1 + Product.VAT_RATE)


egg = Product("Egg", 9.00)
print(Product.VAT_RATE)          # 2. via the class
print(egg.VAT_RATE)              # 3. via an object
print(f"₱{egg.with_vat():.2f}")  # 4. inside a method
Product.STORE = "Nena's Store"   # 5. create later
print(egg.STORE)
