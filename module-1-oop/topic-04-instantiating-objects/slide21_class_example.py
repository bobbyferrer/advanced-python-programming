# Module 1, slide 21: Make two Product objects from one class
class Product:
    pass  # an empty class for now


item1 = Product()  # make one object
item2 = Product()  # make a second object

print(type(item1))
print(isinstance(item1, Product))
print(item1 is item2)
