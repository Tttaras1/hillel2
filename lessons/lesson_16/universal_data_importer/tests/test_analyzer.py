import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from universal_data_importer.models.product import Product
from universal_data_importer.services.analyzer import DataAnalyzer


@pytest.fixture
def products():
    return [
        Product(1, "Mouse", 5, "Electronics"),
        Product(2, "Laptop", 10, "Hardware"),
        Product(3, "USB Cable", 15, "Electronics"),
    ]


def test_calculate_total_value(products):
    analyzer = DataAnalyzer()

    assert analyzer.calculate_total_value(products) == 30


def test_calculate_average_price(products):
    analyzer = DataAnalyzer()

    assert analyzer.calculate_average_price(products) == 10


def test_get_most_expensive(products):
    analyzer = DataAnalyzer()

    assert analyzer.get_most_expensive(products) is products[2]


def test_group_by_category(products):
    analyzer = DataAnalyzer()

    grouped = analyzer.group_by_category(products)

    for element in grouped["Electronics"]:
        assert element in [products[0], products[2]]
    assert grouped["Hardware"] == [products[1]]
