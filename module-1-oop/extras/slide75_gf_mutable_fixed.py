# Module 1, slide 75: A list as a default value is shared by every object (fixed)
class Cart:
    def __init__(self, owner, items=None):
        self.owner = owner
        if items is None:
            items = []              # a new list every time
        self.items = items


ana = Cart("Ana")
ben = Cart("Ben")
ana.items.append("Egg")
print(ben.items)
