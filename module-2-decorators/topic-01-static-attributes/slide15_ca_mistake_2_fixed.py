# Module 2, slide 15: A list as a class attribute is shared by everyone (fixed)
class Cart:
    def __init__(self):
        self.items = []   # a new list for each cart

    def add(self, item):
        self.items.append(item)


ana = Cart()
ben = Cart()
ana.add("Egg")
print(ben.items)
