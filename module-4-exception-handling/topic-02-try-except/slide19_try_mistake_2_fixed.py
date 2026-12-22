# Module 4, slide 19: A bare except hides your real bug (fixed)
prices = {"coffee": 15.00, "pandesal": 5.00}
quantity = 3

try:
    print(prices["coffee"] * quantity)
except KeyError:
    print("Item not found.")
