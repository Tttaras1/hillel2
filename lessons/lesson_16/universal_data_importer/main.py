from pathlib import Path

from .services.analyzer import DataAnalyzer
from .services.exporter import DataExporter
from .services.importer import DataImporter


def main():
    project_dir = Path(__file__).parent
    input_file = project_dir / "data" / "products.json"
    output_file = project_dir / "output" / "products.json"

    products = DataImporter().import_data(input_file)
    analyzer = DataAnalyzer()

    print(f"Imported {len(products)} products")
    print(f"Total value: ${analyzer.calculate_total_value(products):.2f}")
    print(f"Average price: ${analyzer.calculate_average_price(products):.2f}")
    print(f"Most expensive: {analyzer.get_most_expensive(products).name}")
    print(f"Categories: {', '.join(analyzer.group_by_category(products))}")

    DataExporter().export_data(products, output_file)
    print(f"Exported products to {output_file}")


if __name__ == "__main__":
    main()
