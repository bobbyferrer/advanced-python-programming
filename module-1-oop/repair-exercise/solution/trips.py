# trips.py: one jeepney, two trips today.
class Trip:
    def __init__(self, route, fare):
        self.route = route
        self.fare = fare
        self.riders = 0

    def board(self, count):
        self.riders = self.riders + count

    def collected(self):
        return self.fare * self.riders

    def __str__(self):
        return f"{self.route}: ₱{self.collected():,.2f}"


morning = Trip("Cubao - Quiapo", 13.00)
evening = Trip("Quiapo - Cubao", 13.00)
morning.board(20)
evening.board(15)
print(morning)
print(evening)
