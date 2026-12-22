# Module 4, slide 43: Blocks in the wrong order (fixed)
try:
    amount = float("250")
except ValueError:
    print("Bad amount.")
finally:
    print("Logged.")
