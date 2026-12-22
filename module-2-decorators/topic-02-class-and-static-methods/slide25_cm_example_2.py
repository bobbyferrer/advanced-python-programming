# Module 2, slide 25: Find all of today’s specials at the carinderia
class MenuItem:
    all_items = []     # class attribute: every item made

    def __init__(self, name, is_special=False):
        self.name = name
        self.is_special = is_special
        MenuItem.all_items.append(self)

    @classmethod
    def specials(cls):
        return [i for i in cls.all_items if i.is_special]


MenuItem("Chicken Adobo", is_special=True)
MenuItem("Pinakbet")
MenuItem("Sinigang na Baboy", is_special=True)
for item in MenuItem.specials():
    print("Special:", item.name)
