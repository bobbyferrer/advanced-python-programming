# Module 4, slide 37: Close the cash drawer after every sale
def ring_up(price_text):
    print("Drawer opened.")
    try:
        price = float(price_text)
        print(f"  Sold: ₱{price:.2f}")
    except ValueError:
        print(f"  '{price_text}' is not a price.")
    finally:
        print("Drawer closed.")


ring_up("45")
ring_up("forty")
