# Module 3, slide 61: Barangay fees with one loop
class BarangayDocument:
    def fee(self):
        return 50.00


class Indigency(BarangayDocument):
    def fee(self):
        return 0.00


class BusinessClearance(BarangayDocument):
    def fee(self):
        return 500.00


docs = [BarangayDocument(), Indigency(), BusinessClearance()]
for d in docs:
    print(f"{type(d).__name__}: ₱{d.fee():.2f}")
print(f"Total: ₱{sum(d.fee() for d in docs):.2f}")
