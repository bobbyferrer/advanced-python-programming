# Module 4, slide 65: Carinderia orders with else and finally
menu = {"adobo": 90.00, "sinigang": 110.00}


def order(item, qty_text):
    try:
        total = menu[item] * int(qty_text)
    except KeyError:
        print(f"Sorry, no {item} today.")
    except ValueError:
        print("Quantity must be a whole number.")
    else:
        print(f"{qty_text} {item}: ₱{total:.2f}")
    finally:
        print("Next customer!")


order("adobo", "2")
order("lechon", "1")
order("sinigang", "one")
