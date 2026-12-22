# Module 2, slide 47: Giving the setter a different name (wrong on purpose)
class Product:
    @property
    def price(self):
        return self._price

    @price.setter
    def set_price(self, value):   # wrong name
        self._price = value


egg = Product()
egg.price = 10.00
