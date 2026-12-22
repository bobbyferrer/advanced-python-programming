# Module 4, slide 35: Too much code in try gives the wrong message (fixed)
def top_up(text):
    try:
        amount = float(text)
    except ValueError:
        print(f"Not an amount: {text}")
    else:
        points = int(amount) // 100
        print(f"₱{amount:.2f}, {points} points")


top_up("250.50")
