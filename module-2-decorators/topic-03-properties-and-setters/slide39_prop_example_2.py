# Module 2, slide 39: Turn one text of ingredients into a clean list
class Meal:
    def __init__(self, name, ingredients):
        self.name = name
        self.ingredients = ingredients   # one text, commas

    @property
    def ingredient_list(self):
        parts = self.ingredients.split(",")
        return [p.strip() for p in parts if p.strip()]


tapsilog = Meal("Tapsilog", "beef tapa, sinangag ,itlog, ")
print(tapsilog.ingredient_list)
print(len(tapsilog.ingredient_list), "ingredients")
