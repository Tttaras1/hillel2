import unittest

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from universal_data_importer.models.product import Product
from universal_data_importer.services.analyzer import DataAnalyzer


def products():
    return [
        Product(1, "Mouse", 5, "Electronics"),
        Product(2, "Laptop", 10, "Hardware"),
        Product(3, "USB Cable", 15, "Electronics"),
    ]


class TestDataAnalyzer(unittest.TestCase):
    def test_total_value(self):
        analyzer = DataAnalyzer()
        items = products()

        self.assertEqual(analyzer.calculate_total_value(items), 30)

    def test_calculate_total_value(self):
        analyzer = DataAnalyzer()
        items = products()

        self.assertEqual(analyzer.calculate_total_value(items), 30)

    def test_calculate_average_price(self):
        analyzer = DataAnalyzer()
        items = products()

        self.assertEqual(analyzer.calculate_average_price(items), 10)

    def test_get_most_expensive(self):
        analyzer = DataAnalyzer()
        items = products()

        self.assertIs(analyzer.get_most_expensive(items), items[2])

    def test_group_by_category(self):
        analyzer = DataAnalyzer()
        items = products()

        grouped = analyzer.group_by_category(items)

        self.assertEqual(grouped["Electronics"], [items[0], items[2]])
        self.assertEqual(grouped["Hardware"], [items[1]])
