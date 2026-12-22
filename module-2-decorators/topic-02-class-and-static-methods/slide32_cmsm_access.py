# Module 2, slide 32: Three ways to call class and static methods
class Product:
    VAT_RATE = 0.12

    @classmethod
    def set_vat(cls, rate):
        cls.VAT_RATE = rate

    @staticmethod
    def peso(amount):
        return f"₱{amount:,.2f}"

    def receipt(self, price):
        return self.peso(price * (1 + self.VAT_RATE))


Product.set_vat(0.10)           # 1. through the class
egg = Product()
print(egg.VAT_RATE, Product.peso(1250))
print(egg.peso(9))              # 2. through an object
print(egg.receipt(100))         # 3. inside: self.peso(...)
