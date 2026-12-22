# Module 1, slide 44: Forgetting self in a method (fixed)
class Product:
    def __init__(self, name, stock):
        self.name = name
        self.stock = stock

    def restock(self, qty):  # self first
        self.stock = self.stock + qty


eggs = Product("Egg", 30)
eggs.restock(20)
print(eggs.stock)
