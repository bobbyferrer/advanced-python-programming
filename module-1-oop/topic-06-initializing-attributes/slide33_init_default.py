# Module 1, slide 33: Default values: make a parameter optional
class Product:
    def __init__(self, name, price, stock=0):
        self.name = name
        self.price = price
        self.stock = stock  # 0 if no stock was given


load = Product("Load Card", 100.00)
eggs = Product("Egg", 9.00, 30)

print(load.name, load.stock)
print(eggs.name, eggs.stock)
