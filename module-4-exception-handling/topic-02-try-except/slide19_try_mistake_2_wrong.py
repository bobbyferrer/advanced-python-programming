# Module 4, slide 19: A bare except hides your real bug (wrong on purpose)
prices = {"coffee": 15.00, "pandesal": 5.00}

try:
    print(prices["coffee"] * quantity)
except:
    print("Item not found.")
