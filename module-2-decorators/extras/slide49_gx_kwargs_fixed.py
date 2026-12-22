# Module 2, slide 49: A wrapper without **kwargs breaks on qty=6 (fixed)
def with_receipt(func):
    def wrapper(*args, **kwargs):
        print("--- Nena's Store ---")
        return func(*args, **kwargs)
    return wrapper


@with_receipt
def sell(item, qty):
    print(f"Sold {qty} x {item}")


sell("Egg", qty=6)
