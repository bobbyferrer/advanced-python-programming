# Module 4, slide 31: Using e after the except block ends (wrong on purpose)
try:
    amount = int("one hundred")
except ValueError as e:
    print("Bad amount.")

print("Reason:", e)
