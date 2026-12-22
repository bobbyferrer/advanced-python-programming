# Module 3, slide 62: A private PIN with name mangling
class Wallet:
    def __init__(self, owner, pin):
        self.owner = owner
        self.__pin = pin

    def check_pin(self, pin):
        return pin == self.__pin


maya = Wallet("Ben", "2580")
print(maya.check_pin("2580"))
print(maya.check_pin("0000"))
print(vars(maya))
