# Module 4, slide 25: Putting the general error first (fixed)
try:
    price = int("free")
except ValueError:
    print("Price must be a number.")
except Exception:
    print("Something went wrong.")
