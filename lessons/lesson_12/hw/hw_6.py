from functools import wraps
import random
import time
from typing import Any, Callable


def log_execution(func: Callable[..., Any]) -> Callable[..., Any]:
    """Print the function name, arguments, and timing information."""

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        time_start = time.perf_counter()
        result = func(*args, **kwargs)
        time_end = time.perf_counter()
        print(
            f"{func.__name__}function execution starts at {time_start}"
            f"With args={args}, kwargs={kwargs}"
            f"Function finished its execution at {time_end}"
        )
        return result

    return wrapper


def mesaure_time(func: Callable[..., Any]) -> Callable[..., Any]:
    """Print how long the decorated function takes to run."""

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        time_start = time.perf_counter()
        result = func(*args, **kwargs)
        time_end = time.perf_counter()
        print(f"Spend time: {time_end - time_start}")
        return result

    return wrapper


@mesaure_time
def perform_work() -> float:
    """Generate random numbers and return their sum."""
    rand_nums = [random.random() for _ in range(1000000)]

    return sum(rand_nums)


print(perform_work())


def retry(times: int = 5) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Create a decorator that retries a function after division by zero."""

    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        """Wrap a function so it can be tried up to the given number of times."""

        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            """Call the function again when it raises ZeroDivisionError."""
            for attempt in range(times):
                try:
                    return func(*args, **kwargs)
                except ZeroDivisionError:
                    if attempt == times - 1:
                        raise

        return wrapper
    return decorator


@retry(times=5)
def calculate(a: float, b: float) -> float:
    """Divide the first number by the second."""
    return a / b

print(calculate(10, 2))
print(calculate(10, 0))
