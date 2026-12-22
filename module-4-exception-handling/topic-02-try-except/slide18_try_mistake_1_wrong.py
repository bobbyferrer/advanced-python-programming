# Module 4, slide 18: Catching the wrong error type (wrong on purpose)
total = 300.00
people = 0

try:
    share = total / people
except ValueError:
    print("Number of people must be more than 0.")
