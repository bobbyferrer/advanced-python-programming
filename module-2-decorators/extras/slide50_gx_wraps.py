# Module 2, slide 50: A logging decorator, written the right way
from functools import wraps


def log_call(func):
    @wraps(func)                    # keep func's name and docs
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}{args}")
        return func(*args, **kwargs)
    return wrapper


@log_call
def pay_fare(balance, fare):
    return balance - fare


print(pay_fare(500.0, 13.0))
print(pay_fare.__name__)
