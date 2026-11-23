"""Generate the first n Fibonacci numbers."""

from collections.abc import Iterator


def fibonacci_numbers(count: int) -> Iterator[int]:
    """Yield up to count Fibonacci numbers, starting with 0 and 1."""
    if count < 0:
        raise ValueError("count must not be negative")

    previous, current = 0, 1
    for _ in range(count):
        yield previous
        previous, current = current, previous + current
