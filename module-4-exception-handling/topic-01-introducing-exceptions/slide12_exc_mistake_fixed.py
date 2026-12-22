# Module 4, slide 12: Peso amounts with commas (fixed)
amount_text = "1,250"
amount = int(amount_text.replace(",", ""))
print(f"Sales today: ₱{amount:.2f}")
