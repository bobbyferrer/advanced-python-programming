# Module 1, slide 84: One possible answer for the carinderia menu
class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} - ₱{self.price:.2f}"

    def discounted_price(self):
        return self.price * 0.80  # 20% off


adobo = MenuItem("Chicken Adobo", 85.00)
sinigang = MenuItem("Sinigang na Baboy", 110.00)
print(adobo)
print(sinigang)
print(f"Senior price: ₱{sinigang.discounted_price():.2f}")
