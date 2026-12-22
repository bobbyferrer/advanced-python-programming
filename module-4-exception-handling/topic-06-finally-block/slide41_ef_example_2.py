# Module 4, slide 41: finally runs even after return, and even before a crash
def open_drawer(amount):
    try:
        return 500 / amount
    finally:
        print("Drawer closed.")


print("Change:", open_drawer(5))
print("Change:", open_drawer(0))
