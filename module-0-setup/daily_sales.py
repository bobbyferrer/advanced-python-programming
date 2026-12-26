# Module 0 exercise: one day of sales at a sari-sari store.
# It has 3 bugs on purpose. Fix them one at a time.

prices = {"Rice (1 kg)": 52, "Sardines": 28, "Soap": 35}
sold = {"Rice (1 kg)": 3, "Sardines": 5, "soap": 2}


def line_total(item)
    return prices[item] * sold[item]


total = 0
for item in sold:
    amount = line_total(item)
    print(f"{item}: {sold[item]} x ₱{prices[item]} = ₱{amount}")
    total = amount

print(f"Total sales: ₱{total}")
