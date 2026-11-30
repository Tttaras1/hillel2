import csv
import json
import xml.etree.ElementTree as ET
from pathlib import Path


class DataExporter:
    def export_data(self, products, file):
        file_path = Path(file)
        callbacks = {
            ".csv": self._export_csv,
            ".json": self._export_json,
            ".xml": self._export_xml,
        }
        callback = callbacks.get(file_path.suffix.lower())
        if callback is None:
            raise ValueError("Supported formats: .csv, .json, .xml")

        rows = [self._product_to_dict(product) for product in products]
        callback(rows, file_path)

    @staticmethod
    def _product_to_dict(product):
        if isinstance(product, dict):
            return product
        return product.to_dict()

    @staticmethod
    def _export_csv(rows, file_path):
        fields = ["product_id", "name", "price", "category"]
        with file_path.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)

    @staticmethod
    def _export_json(rows, file_path):
        with file_path.open("w", encoding="utf-8") as file:
            json.dump(rows, file, ensure_ascii=False, indent=2)

    @staticmethod
    def _export_xml(rows, file_path):
        root = ET.Element("products")
        for row in rows:
            product = ET.SubElement(root, "product")
            for field, value in row.items():
                ET.SubElement(product, field).text = str(value)

        tree = ET.ElementTree(root)
        ET.indent(tree, space="  ")
        tree.write(file_path, encoding="utf-8", xml_declaration=True)
