# Module 1, slide 38: Inside the class use self; outside use the object’s name
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def label(self):
        return f"{self.name}: ₱{self.price:.2f}"


egg = Product("Egg", 9.00)
print(egg.name)             # outside: egg.
egg.price = 9.50            # change it from outside
print(egg.label())
