# Module 0 exercise, finished: 3 bugs fixed, and the best seller added.

prices = {"Rice (1 kg)": 52, "Sardines": 28, "Soap": 35}
sold = {"Rice (1 kg)": 3, "Sardines": 5, "Soap": 2}


def line_total(item):
    return prices[item] * sold[item]


total = 0
best_item = ""
best_amount = 0
for item in sold:
    amount = line_total(item)
    print(f"{item}: {sold[item]} x ₱{prices[item]} = ₱{amount}")
    total += amount
    if amount > best_amount:
        best_item = item
        best_amount = amount

print(f"Total sales: ₱{total}")
print(f"Best seller: {best_item} (₱{best_amount})")
