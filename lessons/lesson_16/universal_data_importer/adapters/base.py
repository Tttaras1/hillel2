import csv
import logging
import math
from abc import ABC, abstractmethod
from pathlib import Path

from ..models.product import Product


logger = logging.getLogger(__name__)


class DataAdapter(ABC):
    REQUIRED_FIELDS = ("product_id", "name", "price", "category")

    def parse(self, file):
        file_path = Path(file)
        try:
            rows = self.read(file_path)
            return [self._make_product(row) for row in rows]
        except (OSError, UnicodeError, ValueError, TypeError, KeyError, SyntaxError, csv.Error) as error:
            logger.exception("Could not read product data from %s", file_path)
            raise ValueError(f"Could not parse {file_path}: {error}") from error

    @abstractmethod
    def read(self, file_path):
        pass

    def _make_product(self, row):
        if not isinstance(row, dict):
            raise ValueError("Each product record must be a dictionary.")

        missing_fields = []
        for field in self.REQUIRED_FIELDS:
            value = row.get(field)
            if value is None or (isinstance(value, str) and not value.strip()):
                missing_fields.append(field)
        if missing_fields:
            raise ValueError(f"Missing required fields: {', '.join(missing_fields)}")

        try:
            product_id = int(row["product_id"])
            price = float(row["price"])
        except (TypeError, ValueError) as error:
            raise ValueError("Product ID must be an integer and price must be numeric.") from error

        if not math.isfinite(price):
            raise ValueError("Product price must be a finite number.")

        return Product(
            product_id=product_id,
            name=str(row["name"]).strip(),
            price=price,
            category=str(row["category"]).strip(),
        )
