import csv

from .base import DataAdapter


class CSVAdapter(DataAdapter):
    def read(self, file_path):
        with file_path.open("r", newline="", encoding="utf-8") as file:
            return list(csv.DictReader(file))
