# Module 1, slide 37: Read, change and list a product’s attributes
class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock


coke = Product("Coke Mismo", 20.00, 24)
print("Before:", coke.price)

coke.price = 22.00         # change one attribute
print("After:", coke.price)

print(vars(coke))          # see all attributes
