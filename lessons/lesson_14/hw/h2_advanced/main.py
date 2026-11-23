"""Demonstrate the advanced generator exercises."""

from itertools import islice

from fibonacci import fibonacci_numbers
from generator_pipeline import main as run_pipeline
from infinite_generator import generate_sale_ids
from memory_comparison import main as run_memory_comparison
from recursive_traversal import flatten_nested


def main() -> None:
    print("First 10 sale IDs:")
    print(list(islice(generate_sale_ids(), 10)))

    print("\nFirst 10 Fibonacci numbers:")
    print(list(fibonacci_numbers(10)))

    print("\nValues from a nested structure:")
    nested_data = [1, [2, {"items": [3, 4]}], (5, 6)]
    print(list(flatten_nested(nested_data)))

    print("\nCSV memory comparison:")
    run_memory_comparison()

    print("\nGenerator processing pipeline:")
    run_pipeline()


main()
