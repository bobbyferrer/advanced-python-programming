# Module 1, slide 17: The parts of a class, all in one place
class Product:                          # 1. class name
    def __init__(self, name, price):    # 2. constructor
        self.name = name                # 3. attributes
        self.price = price

    def discounted(self, percent):      # 4. a method
        return self.price * (1 - percent / 100)


egg = Product("Egg", 9.00)              # 5. an object
print(egg.name, egg.discounted(20))
