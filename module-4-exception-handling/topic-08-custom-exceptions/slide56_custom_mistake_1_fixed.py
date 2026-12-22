# Module 4, slide 56: Forgetting to inherit from Exception (fixed)
class InsufficientBalanceError(Exception):
    pass


raise InsufficientBalanceError("₱380 short")
