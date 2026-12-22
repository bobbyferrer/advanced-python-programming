# Module 2, slide 14: Changing a class attribute through self (wrong on purpose)
class Product:
    count = 0

    def __init__(self, name):
        self.name = name
        self.count = self.count + 1   # wrong name


egg = Product("Egg")
soap = Product("Bath Soap")
print(Product.count)
