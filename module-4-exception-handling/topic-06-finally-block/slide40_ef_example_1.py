# Module 4, slide 40: Send money: success, failure, and a log every time
def send_money(balance, amount_text):
    try:
        amount = float(amount_text)
    except ValueError:
        print(f"  ✗ '{amount_text}' is not an amount.")
    else:
        left = balance - amount
        print(f"  ✓ Sent ₱{amount:.2f}. Left: ₱{left:.2f}")
    finally:
        print("  Attempt logged.")


print("Try 1:")
send_money(1000.00, "250")
print("Try 2:")
send_money(1000.00, "two hundred")
