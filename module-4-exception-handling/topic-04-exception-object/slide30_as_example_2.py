# Module 4, slide 30: Keep an error log with e
menu = {"adobo": 90.00, "sinigang": 110.00}
error_log = []

for order in ["adobo", "kare-kare", "sinigang"]:
    try:
        print(f"{order}: ₱{menu[order]:.2f}")
    except KeyError as e:
        print(f"{order}: not on the menu today")
        print("  e.args:", e.args)
        error_log.append(repr(e))

print("Log:", error_log)
