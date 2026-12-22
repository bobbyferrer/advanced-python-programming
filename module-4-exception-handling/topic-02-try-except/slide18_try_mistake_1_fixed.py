# Module 4, slide 18: Catching the wrong error type (fixed)
total = 300.00
people = 0

try:
    share = total / people
except ZeroDivisionError:
    print("Number of people must be more than 0.")
