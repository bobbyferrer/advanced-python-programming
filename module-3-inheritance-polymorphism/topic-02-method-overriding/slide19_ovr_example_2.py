# Module 3, slide 19: Override data, not just methods: VAT-exempt rice
class Product:
    VAT_RATE = 0.12

    def __init__(self, name, price):
        self.name = name
        self.price = price

    def price_with_vat(self):
        return round(self.price * (1 + self.VAT_RATE), 2)


class BasicGood(Product):      # VAT-exempt, like rice
    VAT_RATE = 0.0


soap = Product("Bath Soap", 28.50)
rice = BasicGood("Rice 1kg", 52.00)
print(soap.price_with_vat())
print(rice.price_with_vat())
