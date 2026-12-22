# Module 1, slide 75: A list as a default value is shared by every object (wrong on purpose)
class Cart:
    def __init__(self, owner, items=[]):
        self.owner = owner
        self.items = items


ana = Cart("Ana")
ben = Cart("Ben")
ana.items.append("Egg")
print(ben.items)
