# Module 2, slide 63: senior_price as a property
class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    @property
    def senior_price(self):
        return self.price * 0.80


sinigang = MenuItem("Sinigang na Baboy", 110.00)
print(f"₱{sinigang.senior_price:,.2f}")
sinigang.price = 120.00
print(f"₱{sinigang.senior_price:,.2f}")
