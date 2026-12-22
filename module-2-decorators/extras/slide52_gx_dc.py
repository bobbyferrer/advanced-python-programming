# Module 2, slide 52: The Product class as a dataclass
from dataclasses import dataclass


@dataclass
class Product:
    name: str
    price: float
    stock: int = 0

    def sell(self, qty):
        self.stock = self.stock - qty


egg = Product("Egg", 9.0, 30)
egg.sell(6)
print(egg)
print(egg == Product("Egg", 9.0, 24))
