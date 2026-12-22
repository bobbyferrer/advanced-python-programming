# Module 2, slide 15: A list as a class attribute is shared by everyone (wrong on purpose)
class Cart:
    items = []        # ONE list shared by ALL carts

    def add(self, item):
        self.items.append(item)


ana = Cart()
ben = Cart()
ana.add("Egg")
print(ben.items)
