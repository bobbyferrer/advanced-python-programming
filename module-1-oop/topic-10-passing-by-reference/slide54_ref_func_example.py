# Module 1, slide 54: A function that pays a jeepney fare from an e-wallet
class Wallet:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance


def pay_fare(wallet, fare):
    wallet.balance = wallet.balance - fare


ana = Wallet("Ana", 500.00)
pay_fare(ana, 13.00)  # jeepney to work
pay_fare(ana, 13.00)  # jeepney home

print(f"Ana's balance: ₱{ana.balance:,.2f}")
