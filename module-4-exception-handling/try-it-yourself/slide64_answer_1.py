# Module 4, slide 64: parse_km raises, the loop catches
def parse_km(text):
    km = float(text)
    if km < 0:
        raise ValueError("Distance cannot be negative.")
    return km


for text in ["5", "five", "-2"]:
    try:
        km = parse_km(text)
        print(f"{text}: {km} km")
    except ValueError as e:
        print(f"{text}: {e}")
