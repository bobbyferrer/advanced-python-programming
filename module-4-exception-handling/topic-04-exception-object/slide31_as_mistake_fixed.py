# Module 4, slide 31: Using e after the except block ends (fixed)
reason = ""
try:
    amount = int("one hundred")
except ValueError as e:
    print("Bad amount.")
    reason = str(e)

print("Reason:", reason)
