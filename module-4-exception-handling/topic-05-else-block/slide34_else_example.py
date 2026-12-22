# Module 4, slide 34: Top up a wallet only when the amount is valid
balance = 500.00

for text in ["300", "three hundred"]:
    try:
        amount = float(text)
    except ValueError:
        print(f"'{text}' is not an amount.")
    else:
        balance = balance + amount
        print(f"Added ₱{amount:.2f}. Balance: ₱{balance:.2f}")
