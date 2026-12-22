# Module 1, slide 28: Misspelling __init__ (wrong on purpose)
class Product:
    def _init_(self, name, price):  # 1 underscore
        self.name = name
        self.price = price


noodles = Product("Pancit Canton", 15.00)
