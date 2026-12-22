# Module 4, slide 43: Blocks in the wrong order (wrong on purpose)
try:
    amount = float("250")
finally:
    print("Logged.")
except ValueError:
    print("Bad amount.")
