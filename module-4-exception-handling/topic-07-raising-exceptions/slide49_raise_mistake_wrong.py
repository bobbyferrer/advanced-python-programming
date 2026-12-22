# Module 4, slide 49: Raising a plain string (wrong on purpose)
def pay(amount):
    if amount <= 0:
        raise "Amount must be more than 0."


pay(0)
