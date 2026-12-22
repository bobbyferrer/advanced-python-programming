# Module 2, slide 14: Changing a class attribute through self (fixed)
class Product:
    count = 0

    def __init__(self, name):
        self.name = name
        Product.count = Product.count + 1


egg = Product("Egg")
soap = Product("Bath Soap")
print(Product.count)
