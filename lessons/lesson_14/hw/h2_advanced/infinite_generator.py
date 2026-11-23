"""Generate unique sale IDs without an end condition."""

from collections.abc import Iterator
from itertools import islice


def generate_sale_ids(start: int = 1) -> Iterator[int]:
    """Yield unique, consecutive sale IDs from start."""
    sale_id = start
    while True:
        yield sale_id
        sale_id += 1


if __name__ == "__main__":
    for sale_id in islice(generate_sale_ids(), 10):
        print(sale_id)
