# Module 4, slide 16: Catch a bad fare instead of crashing
fare_text = "ten"

try:
    fare = int(fare_text)
    print("Fare:", fare)
except ValueError:
    print("Please type the fare as a number, like 13.")

print("Program still running.")
