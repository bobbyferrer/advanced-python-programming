# Module 4, slide 24: Group errors in a tuple
def safe_divide(text_a, text_b):
    try:
        return int(text_a) / int(text_b)
    except (ValueError, ZeroDivisionError):
        return None


print(safe_divide("100", "4"))
print(safe_divide("100", "zero"))
print(safe_divide("100", "0"))
