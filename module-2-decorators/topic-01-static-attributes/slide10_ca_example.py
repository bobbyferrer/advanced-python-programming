# Module 2, slide 10: A shared VAT rate and a product counter
class Product:
    VAT_RATE = 0.12      # class attribute: shared
    count = 0            # how many products were made

    def __init__(self, name, price):
        self.name = name     # instance attributes:
        self.price = price   # each object has its own
        Product.count = Product.count + 1


egg = Product("Egg", 9.00)
soap = Product("Bath Soap", 28.50)
print(Product.count)
print(egg.VAT_RATE, soap.VAT_RATE)
print(f"₱{soap.price * (1 + Product.VAT_RATE):,.2f}")
