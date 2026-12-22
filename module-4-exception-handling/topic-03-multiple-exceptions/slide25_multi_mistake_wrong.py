# Module 4, slide 25: Putting the general error first (wrong on purpose)
try:
    price = int("free")
except Exception:
    print("Something went wrong.")
except ValueError:
    print("Price must be a number.")
