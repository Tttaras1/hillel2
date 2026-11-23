"""Yield leaf values from nested lists, tuples, and dictionaries."""

from collections.abc import Iterator
from typing import Any


def flatten_nested(data: Any) -> Iterator[Any]:
    """Yield values from nested containers in their original order."""
    if isinstance(data, dict):
        for value in data.values():
            yield from flatten_nested(value)
    elif isinstance(data, (list, tuple)):
        for value in data:
            yield from flatten_nested(value)
    else:
        yield data
