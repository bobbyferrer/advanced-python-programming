# Module 2, slide 47: Giving the setter a different name (fixed)
class Product:
    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):   # same name
        self._price = value


egg = Product()
egg.price = 10.00
print(egg.price)
