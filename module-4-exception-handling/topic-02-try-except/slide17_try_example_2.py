# Module 4, slide 17: Skip bad entries in a loop and keep counting
entries = ["25", "abc", "40", "", "15"]
total = 0

for text in entries:
    try:
        total += int(text)
    except ValueError:
        print(f"Skipped bad entry: {text!r}")

print(f"Total sales: ₱{total:.2f}")
