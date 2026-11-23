"""Compare peak memory for full CSV loading and generator processing."""

import csv
import gc
import tracemalloc
from pathlib import Path
from typing import Iterator


DATA_FILE = (
    Path(__file__).parents[1]
    / "data_processing_engine"
    / "data"
    / "sales.csv"
)


def read_rows(file_path: str | Path) -> Iterator[dict[str, str]]:
    """Yield CSV rows one at a time."""
    with Path(file_path).open(newline="", encoding="utf-8") as source:
        yield from csv.DictReader(source)


def measure_full_load(file_path: str | Path) -> tuple[int, int]:
    """Return row count and peak bytes after loading all rows into a list."""
    gc.collect()
    tracemalloc.start()
    rows = list(read_rows(file_path))
    _, peak_bytes = tracemalloc.get_traced_memory()
    row_count = len(rows)
    tracemalloc.stop()
    del rows
    return row_count, peak_bytes


def measure_generator(file_path: str | Path) -> tuple[int, int]:
    """Return row count and peak bytes while consuming a generator."""
    gc.collect()
    tracemalloc.start()
    row_count = sum(1 for _ in read_rows(file_path))
    _, peak_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return row_count, peak_bytes


def main() -> None:
    list_count, list_peak = measure_full_load(DATA_FILE)
    generator_count, generator_peak = measure_generator(DATA_FILE)

    print(f"Rows loaded into list: {list_count}")
    print(f"List peak memory: {list_peak:,} bytes")
    print(f"Rows processed by generator: {generator_count}")
    print(f"Generator peak memory: {generator_peak:,} bytes")
    if generator_peak < list_peak:
        print("Conclusion: generator processing used less peak memory.")
    else:
        print("Conclusion: this sample did not show lower generator peak memory.")


if __name__ == "__main__":
    main()
