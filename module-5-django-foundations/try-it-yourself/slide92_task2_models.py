# file: wallet/models.py
from decimal import Decimal   # top of the file

class Transaction(TimeStampedModel):
    BIG_AMOUNT = Decimal("1000.00")
    # … fields and other methods stay the same …

    @property
    def is_big(self):
        return self.amount >= self.BIG_AMOUNT
