import json

from .base import DataAdapter


class JSONAdapter(DataAdapter):
    def read(self, file_path):
        with file_path.open("r", encoding="utf-8") as file:
            rows = json.load(file)

        if not isinstance(rows, list):
            raise ValueError("JSON data must be a list of products.")
        return rows
