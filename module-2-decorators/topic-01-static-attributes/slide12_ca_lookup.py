# Module 2, slide 12: How Python finds egg.VAT_RATE
class Product:
    VAT_RATE = 0.12

    def __init__(self, name, price):
        self.name = name
        self.price = price


egg = Product("Egg", 9.00)
soap = Product("Bath Soap", 28.50)
Product.VAT_RATE = 0.10    # change it on the class
print(egg.VAT_RATE, soap.VAT_RATE)
print("VAT_RATE" in vars(egg))
