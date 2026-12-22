# Module 4, slide 5: By the end, you will be able to read every line of this
class InsufficientBalanceError(Exception):       # Topic 8
    pass


def pay(balance, amount):                         # Topic 7
    if amount > balance:
        raise InsufficientBalanceError("Not enough balance!")
    return balance - amount


try:                                              # Topic 2
    new_balance = pay(100.00, 250.00)
except InsufficientBalanceError as e:             # Topics 3-4
    print("Payment failed:", e)
else:                                             # Topic 5
    print("New balance:", new_balance)
finally:                                          # Topic 6
    print("Transaction logged.")
