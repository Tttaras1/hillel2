from pathlib import Path

from ..adapters.csv_adapter import CSVAdapter
from ..adapters.json_adapter import JSONAdapter
from ..adapters.xml_adapter import XMLAdapter


class DataImporter:
    def __init__(self):
        self._adapters = {
            ".csv": CSVAdapter(),
            ".json": JSONAdapter(),
            ".xml": XMLAdapter(),
        }

    def import_data(self, file):
        file_path = Path(file)
        adapter = self._adapters.get(file_path.suffix.lower())

        if adapter is None:
            supported_formats = ", ".join(self._adapters.keys())
            raise ValueError(
                f"Unsupported file format: {file_path.suffix or '(no extension)'}. "
                f"Supported formats: {supported_formats}"
            )

        return adapter.parse(file_path)
