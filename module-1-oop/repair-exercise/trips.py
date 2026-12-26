# trips.py: one jeepney, two trips today. It has 3 bugs.
class Trip:
    def __init__(self, route, fare):
        self.route = route
        self.fare = fare
        self.riders = 0

    def board(count):
        self.riders = self.riders + count

    def collected(self):
        return self.fare * self.riders

    def __str__(self):
        print(f"{self.route}: ₱{self.collected():,.2f}")


morning = Trip("Cubao - Quiapo", 13.00)
evening = morning
evening.route = "Quiapo - Cubao"
morning.board(20)
evening.board(15)
print(morning)
print(evening)
