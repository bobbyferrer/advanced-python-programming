# Module 4, slide 29: Split a bill and show the real reason
def split_bill(total_text, people_text):
    try:
        share = float(total_text) / int(people_text)
        print(f"Each pays ₱{share:.2f}")
    except (ValueError, ZeroDivisionError) as e:
        print("Error type:", type(e).__name__)
        print("Message:", e)


split_bill("1200", "4")
split_bill("1200", "four")
split_bill("1200", "0")
