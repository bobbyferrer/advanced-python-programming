# Module 4, slide 49: Raising a plain string (fixed)
def pay(amount):
    if amount <= 0:
        raise ValueError("Amount must be more than 0.")


try:
    pay(0)
except ValueError as e:
    print("Error:", e)
