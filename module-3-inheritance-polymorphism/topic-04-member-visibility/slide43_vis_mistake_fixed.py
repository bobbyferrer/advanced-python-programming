# Module 3, slide 43: A child class can’t see the parent’s __private name (fixed)
class Wallet:
    def __init__(self, owner, pin):
        self.owner = owner
        self._pin = pin


class SavingsWallet(Wallet):
    def reset_pin(self, new_pin):
        if self._pin == new_pin:
            print("Choose a different PIN")


SavingsWallet("Ana", "4321").reset_pin("4321")
