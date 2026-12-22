# Module 2, slide 49: A wrapper without **kwargs breaks on qty=6 (wrong on purpose)
def with_receipt(func):
    def wrapper(*args):
        print("--- Nena's Store ---")
        return func(*args)
    return wrapper


@with_receipt
def sell(item, qty):
    print(f"Sold {qty} x {item}")


sell("Egg", qty=6)
