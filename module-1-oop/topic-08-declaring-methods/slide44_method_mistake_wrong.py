# Module 1, slide 44: Forgetting self in a method (wrong on purpose)
class Product:
    def __init__(self, name, stock):
        self.name = name
        self.stock = stock

    def restock(qty):  # self is missing
        self.stock = self.stock + qty


eggs = Product("Egg", 30)
eggs.restock(20)
