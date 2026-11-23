"""Build a CSV processing pipeline from separate generator stages."""

import csv
from collections import defaultdict
from decimal import Decimal
from pathlib import Path
from typing import Iterator


DATA_FILE = (
    Path(__file__).parents[1]
    / "data_processing_engine"
    / "data"
    / "sales.csv"
)
Sale = dict[str, object]
RawSale = dict[str, str]


def csv_reader(file_path: str | Path) -> Iterator[RawSale]:
    """Yield raw rows from a CSV file."""
    with Path(file_path).open(newline="", encoding="utf-8") as source:
        yield from csv.DictReader(source)


def validate_sales(rows: Iterator[RawSale]) -> Iterator[Sale]:
    """Convert valid CSV rows to typed sale records and skip invalid rows."""
    for row in rows:
        try:
            sale: Sale = {
                "id": int(row["id"]),
                "product": row["product"].strip(),
                "category": row["category"].strip(),
                "quantity": int(row["quantity"]),
                "price": Decimal(row["price"]),
                "status": row["status"].strip().lower(),
            }
        except (KeyError, TypeError, ValueError):
            continue

        if (
            sale["id"] <= 0
            or not sale["product"]
            or not sale["category"]
            or sale["quantity"] <= 0
            or sale["price"] < 0
            or not sale["status"]
        ):
            continue
        yield sale


def filter_sales(sales: Iterator[Sale], status: str) -> Iterator[Sale]:
    """Yield records with the requested status."""
    wanted_status = status.lower()
    for sale in sales:
        if sale["status"] == wanted_status:
            yield sale


def transform_sales(sales: Iterator[Sale]) -> Iterator[Sale]:
    """Add a calculated revenue value to each sale record."""
    for sale in sales:
        transformed = dict(sale)
        transformed["revenue"] = (
            Decimal(str(sale["quantity"])) * Decimal(str(sale["price"]))
        )
        yield transformed


def generate_batches(sales: Iterator[Sale], batch_size: int) -> Iterator[list[Sale]]:
    """Yield lists of at most batch_size sale records."""
    if batch_size <= 0:
        raise ValueError("batch_size must be greater than zero")

    batch: list[Sale] = []
    for sale in sales:
        batch.append(sale)
        if len(batch) == batch_size:
            yield batch
            batch = []
    if batch:
        yield batch


def analytics(batches: Iterator[list[Sale]]) -> Iterator[dict[str, object]]:
    """Yield a summary after processing every batch."""
    sale_count = 0
    total_revenue = Decimal("0.00")
    revenue_by_category: dict[str, Decimal] = defaultdict(lambda: Decimal("0.00"))

    for batch in batches:
        for sale in batch:
            sale_count += 1
            revenue = Decimal(str(sale["revenue"]))
            total_revenue += revenue
            revenue_by_category[str(sale["category"])] += revenue
        yield {
            "sales_processed": sale_count,
            "total_revenue": total_revenue.quantize(Decimal("0.01")),
            "revenue_by_category": dict(revenue_by_category),
        }


def build_pipeline(file_path: str | Path = DATA_FILE) -> Iterator[dict[str, object]]:
    """Connect the CSV reader, validator, filter, transformer, batches, and analytics."""
    raw_rows = csv_reader(file_path)
    valid_sales = validate_sales(raw_rows)
    completed_sales = filter_sales(valid_sales, "completed")
    transformed_sales = transform_sales(completed_sales)
    batches = generate_batches(transformed_sales, batch_size=20)
    yield from analytics(batches)


def main() -> None:
    summaries = build_pipeline()
    latest_summary = None
    for latest_summary in summaries:
        pass

    if latest_summary is None:
        print("No completed sales to analyze.")
        return
    print(f"Completed sales processed: {latest_summary['sales_processed']}")
    print(f"Completed sales revenue: {latest_summary['total_revenue']:.2f}")
    print("Revenue by category:")
    for category, revenue in latest_summary["revenue_by_category"].items():
        print(f"  {category}: {revenue:.2f}")


if __name__ == "__main__":
    main()
