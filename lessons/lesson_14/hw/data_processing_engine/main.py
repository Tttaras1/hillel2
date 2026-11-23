"""Run the sales analytics report."""

from generators.sales_generator import DATA_FILE, read_sales
from services.analytics import (
    calculate_average_check,
    calculate_total_revenue,
    collect_sales_stats,
    count_completed_sales,
    count_sales,
    find_most_popular_product,
    find_most_profitable_category,
    get_top_products,
)


def main() -> None:
    stats = collect_sales_stats(read_sales(DATA_FILE))

    print("========== SALES ANALYTICS ==========")
    print(f"\nTotal sales: {count_sales(stats)}")
    print(f"Completed sales: {count_completed_sales(stats)}")
    print(f"Total revenue: {calculate_total_revenue(stats):.2f}")
    print(f"Average check: {calculate_average_check(stats):.2f}")
    print("Most popular product:")
    print(find_most_popular_product(stats) or "No sales")
    print("Most profitable category:")
    print(find_most_profitable_category(stats) or "No completed sales")
    print("Top 5 products:")
    for rank, product in enumerate(get_top_products(stats), start=1):
        print(f"{rank}. {product['product']} - {product['revenue']:.2f}")
    print("\n=====================================")


if __name__ == "__main__":
    main()
