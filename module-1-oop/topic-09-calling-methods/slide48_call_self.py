# Module 1, slide 48: A method can call another method with self
class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def can_sell(self, qty):
        return qty <= self.stock

    def sell(self, qty):
        if not self.can_sell(qty):      # call another method
            return 0.0
        self.stock = self.stock - qty
        return self.price * qty


egg = Product("Egg", 9.00, 30)
print(egg.sell(6))
print(egg.sell(100))
print(egg.stock)
