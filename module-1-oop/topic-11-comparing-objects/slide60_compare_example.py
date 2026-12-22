# Module 1, slide 60: Without __eq__, equal-looking products are not ==
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


a = Product("Egg", 9.00)
b = Product("Egg", 9.00)   # same values, separate object
c = a                      # same object, second name

print(a == b)
print(a is b)
print(a is c)
