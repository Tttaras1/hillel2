"""Read sales records from a CSV file one record at a time."""

import csv
from pathlib import Path
from typing import Iterable, Iterator, TypeVar


DATA_FILE = Path(__file__).parents[1] / "data" / "sales.csv"
T = TypeVar("T")


def read_sales(
    file_path: str | Path = DATA_FILE,
) -> Iterator[dict[str, object]]:
    """Yield typed sales records from a CSV file."""
    with Path(file_path).open(newline="", encoding="utf-8") as sales_file:
        for row in csv.DictReader(sales_file):
            yield {
                "id": int(row["id"]),
                "product": row["product"],
                "category": row["category"],
                "quantity": int(row["quantity"]),
                "price": float(row["price"]),
                "status": row["status"],
            }


def filter_sales(
    sales: Iterable[dict[str, object]],
    status: str,
) -> Iterator[dict[str, object]]:
    """Yield only sales records with the requested status."""
    for sale in sales:
        if sale["status"] == status:
            yield sale


def calculate_revenue(
    sales: Iterable[dict[str, object]],
) -> Iterator[float]:
    """Yield the cumulative revenue after each sale."""
    revenue = 0.0
    for sale in sales:
        revenue += int(sale["quantity"]) * float(sale["price"])
        yield round(revenue, 2)


def generate_batches(items: Iterable[T], batch_size: int) -> Iterator[list[T]]:
    """Yield lists with up to batch_size items each."""
    if batch_size <= 0:
        raise ValueError("batch_size must be greater than zero")

    batch: list[T] = []
    for item in items:
        batch.append(item)
        if len(batch) == batch_size: 
            yield batch
            batch = []
    if batch:
        yield batch


def generate_top_products(
    sales: Iterable[dict[str, object]],
    limit: int | None = None,
) -> Iterator[dict[str, object]]:
    """Yield product summaries ordered by revenue, from highest to lowest."""
    if limit is not None and limit < 0:
        raise ValueError("limit must not be negative")

    products: dict[str, dict[str, object]] = {}
    for sale in sales:
        name = str(sale["product"])
        quantity = int(sale["quantity"])
        revenue = quantity * float(sale["price"])
        summary = products.setdefault(
            name,
            {"product": name, "quantity": 0, "revenue": 0.0},
        )
        summary["quantity"] = int(summary["quantity"]) + quantity
        summary["revenue"] = float(summary["revenue"]) + revenue

    ordered_products = sorted(
        products.values(),
        key=lambda product: (-float(product["revenue"]), str(product["product"])),
    )
    if limit is not None:
        ordered_products = ordered_products[:limit]
    for product in ordered_products:
        product["revenue"] = round(float(product["revenue"]), 2)
        yield product
