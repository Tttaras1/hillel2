from functools import wraps
import time
import random


def log_func_time(func):
    @wraps(func)
    def wrapper(*args):
        time_start = time.perf_counter()
        result = func(*args)
        time_end = time.perf_counter()
        print(f"Spend time: {time_end - time_start}")
        return result
    return wrapper

@log_func_time
def perform_work() -> float:
    """Calculates sum of 2 numbers
    Args:
        a, b: numbers to sum
    """
    rand_nums = [ random.random() for _ in range(1000000)]

    return sum(rand_nums)

print(perform_work())