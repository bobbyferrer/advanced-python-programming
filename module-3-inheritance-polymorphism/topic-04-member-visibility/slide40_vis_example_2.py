# Module 3, slide 40: Two underscores: Python renames the attribute
class Wallet:
    def __init__(self, owner, pin):
        self.owner = owner
        self.__pin = pin            # name mangling

    def check_pin(self, pin):
        return pin == self.__pin


gcash = Wallet("Ana", "4321")
print(gcash.check_pin("4321"))
print(vars(gcash))
print(gcash.__pin)
