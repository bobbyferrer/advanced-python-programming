# Module 4, slide 23: One function, three possible errors
stock = {"coffee": 50, "sugar": 20}


def price_per_pack(item, total, packs_text):
    try:
        packs = int(packs_text)
        left = stock[item]
        print(f"{item}: ₱{total / packs:.2f} each, {left} left")
    except ValueError:
        print("Packs must be a whole number.")
    except KeyError:
        print(f"We don't sell {item}.")
    except ZeroDivisionError:
        print("Packs cannot be 0.")


price_per_pack("coffee", 120, "10")
price_per_pack("coffee", 120, "ten")
price_per_pack("milk", 120, "10")
price_per_pack("sugar", 120, "0")
