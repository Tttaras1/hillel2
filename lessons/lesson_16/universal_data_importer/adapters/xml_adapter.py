import xml.etree.ElementTree as ET

from .base import DataAdapter


class XMLAdapter(DataAdapter):
    def read(self, file_path):
        with file_path.open("r", encoding="utf-8") as file:
            root = ET.parse(file).getroot()

        return [
            {
                "product_id": product.findtext("product_id") or product.findtext("id"),
                "name": product.findtext("name"),
                "price": product.findtext("price"),
                "category": product.findtext("category"),
            }
            for product in root.findall("product")
        ]
