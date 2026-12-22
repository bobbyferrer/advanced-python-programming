# Module 3, slide 60: ComboMeal extends MenuItem with super()
class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} - ₱{self.price:.2f}"


class ComboMeal(MenuItem):
    def __init__(self, name, price, drink):
        super().__init__(name, price)
        self.drink = drink

    def __str__(self):
        return f"{super().__str__()} + {self.drink}"


print(MenuItem("Pork Sisig", 120))
print(ComboMeal("Sisig Combo", 150, "Iced Tea"))
