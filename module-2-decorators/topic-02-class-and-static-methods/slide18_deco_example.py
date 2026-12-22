# Module 2, slide 18: A decorator that prints a receipt header and footer
def with_receipt(func):
    def wrapper(*args):
        print("--- Nena's Store ---")
        result = func(*args)
        print("--- Thank you! ---")
        return result
    return wrapper


@with_receipt
def sell(item, qty):
    print(f"Sold {qty} x {item}")


sell("Egg", 6)
