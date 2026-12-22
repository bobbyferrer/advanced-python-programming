# Module 4, slide 56: Forgetting to inherit from Exception (wrong on purpose)
class InsufficientBalanceError:
    pass


raise InsufficientBalanceError("₱380 short")
