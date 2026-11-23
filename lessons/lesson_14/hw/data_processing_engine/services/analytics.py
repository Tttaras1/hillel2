"""Calculate sales metrics with one pass over the sales records."""

from collections import Counter, defaultdict
from decimal import Decimal
from typing import Iterable


Sale = dict[str, object]
SalesStats = dict[str, object]


def collect_sales_stats(sales: Iterable[Sale]) -> SalesStats:
    """Read each sale once and store only counts and grouped totals."""
    stats: SalesStats = {
        "total_sales": 0,
        "completed_sales": 0,
        "total_revenue": Decimal("0.00"),
        "sales_by_product": Counter(),
        "revenue_by_product": defaultdict(lambda: Decimal("0.00")),
        "revenue_by_category": defaultdict(lambda: Decimal("0.00")),
    }

    for sale in sales:
        stats["total_sales"] = int(stats["total_sales"]) + 1
        product = str(sale["product"])
        sales_by_product: Counter[str] = stats["sales_by_product"]
        sales_by_product[product] += 1

        if str(sale["status"]).lower() != "completed":
            continue

        quantity = int(sale["quantity"])
        price = Decimal(str(sale["price"]))
        sale_revenue = quantity * price
        stats["completed_sales"] = int(stats["completed_sales"]) + 1
        stats["total_revenue"] = Decimal(stats["total_revenue"]) + sale_revenue

        revenue_by_product: dict[str, Decimal] = stats["revenue_by_product"]
        revenue_by_category: dict[str, Decimal] = stats["revenue_by_category"]
        revenue_by_product[product] += sale_revenue
        revenue_by_category[str(sale["category"])] += sale_revenue

    return stats


def count_sales(stats: SalesStats) -> int:
    """Return the total number of sale records."""
    return int(stats["total_sales"])


def count_completed_sales(stats: SalesStats) -> int:
    """Return the number of completed sale records."""
    return int(stats["completed_sales"])


def calculate_total_revenue(stats: SalesStats) -> Decimal:
    """Return revenue from completed sales."""
    return Decimal(stats["total_revenue"]).quantize(Decimal("0.01"))


def calculate_average_check(stats: SalesStats) -> Decimal:
    """Return completed-sale revenue divided by the number of completed sales."""
    completed_sales = count_completed_sales(stats)
    if not completed_sales:
        return Decimal("0.00")
    return (calculate_total_revenue(stats) / completed_sales).quantize(Decimal("0.01"))


def find_most_popular_product(stats: SalesStats) -> str | None:
    """Return the product name with the most sale records."""
    product_counts: Counter[str] = stats["sales_by_product"]
    if not product_counts:
        return None
    return min(product_counts, key=lambda name: (-product_counts[name], name))


def find_most_profitable_category(stats: SalesStats) -> str | None:
    """Return the category with the highest completed-sale revenue."""
    category_revenue: dict[str, Decimal] = stats["revenue_by_category"]
    if not category_revenue:
        return None
    return min(category_revenue, key=lambda name: (-category_revenue[name], name))


def get_top_products(
    stats: SalesStats,
    limit: int = 5,
) -> list[dict[str, str | Decimal]]:
    """Return product revenue summaries, from highest to lowest."""
    if limit < 0:
        raise ValueError("limit must not be negative")

    product_revenue: dict[str, Decimal] = stats["revenue_by_product"]
    ranked_products = sorted(
        product_revenue.items(),
        key=lambda item: (-item[1], item[0]),
    )[:limit]
    return [
        {"product": name, "revenue": revenue.quantize(Decimal("0.01"))}
        for name, revenue in ranked_products
    ]

