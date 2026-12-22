# Module 4, slide 35: Too much code in try gives the wrong message (wrong on purpose)
def top_up(text):
    try:
        amount = float(text)
        points = int(text) // 100
        print(f"₱{amount:.2f}, {points} points")
    except ValueError:
        print(f"Not an amount: {text}")


top_up("250.50")
