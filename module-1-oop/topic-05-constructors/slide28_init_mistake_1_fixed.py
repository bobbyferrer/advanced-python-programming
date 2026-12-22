# Module 1, slide 28: Misspelling __init__ (fixed)
class Product:
    def __init__(self, name, price):  # 2 + 2
        self.name = name
        self.price = price


noodles = Product("Pancit Canton", 15.00)
print(noodles.name)
