"""Iterate over sales records, with an optional category filter."""

from typing import Iterator

class SalesIterator(Iterator[dict[str, object]]):
    """Yield each matching sales record from a collection."""

    def __init__(
        self,
        sales_collection: list[dict[str, object]],
        category: str | None = None,
    ) -> None:
        self._sales_collection = sales_collection
        self._category = category
        self._curr_idx = 0

    def __iter__(self) -> "SalesIterator":
        return self

    def __next__(self) -> dict[str, object]:
        while self._curr_idx < len(self._sales_collection):
            sale = self._sales_collection[self._curr_idx]
            self._curr_idx += 1
            if self._category is None or sale["category"] == self._category:
                return sale
        raise StopIteration
