# Module 4, slide 53: SoldOutError: a helper raises, the caller catches
class SoldOutError(Exception):
    pass


stock = {"pandesal": 10, "ensaymada": 0}


def sell(item, qty):
    if stock[item] < qty:
        raise SoldOutError(f"Only {stock[item]} {item} left.")
    stock[item] -= qty


for item, qty in [("pandesal", 4), ("ensaymada", 2)]:
    try:
        sell(item, qty)
    except SoldOutError as e:
        print("Sorry:", e)
    else:
        print(f"Sold {qty} {item}.")
