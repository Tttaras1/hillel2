# Завдання 5. Патерн Template Method — система імпорту даних
from abc import ABC, abstractmethod
from io import StringIO
from typing import Any
import csv
import json
import xml.etree.ElementTree as ET

csv_source = """name,age
Anna,30
Oleh,25
"""

json_source = """
[
    {"name": "Anna", "age": 30},
    {"name": "Oleh", "age": 25}
]
"""

xml_source = """
<records>
    <record><name>Anna</name><age>30</age></record>
    <record><name>Oleh</name><age>25</age></record>
</records>
"""


class DataLoadError(Exception):
    def __init__(self, message: str) -> None:
        self._message = message

    def __str__(self) -> str:
        return f"Loading error - {self._message}"


class DataValidationError(Exception):
    def __init__(self, message: str) -> None:
        self._message = message

    def __str__(self) -> str:
        return f"Validating error - {self._message}"


class DataTransformingError(Exception):
    def __init__(self, message: str) -> None:
        self._message = message

    def __str__(self) -> str:
        return f"Transforming error - {self._message}"


class DataSavingError(Exception):
    def __init__(self, message: str) -> None:
        self._message = message

    def __str__(self) -> str:
        return f"Validating error - {self._message}"


class DataImporter(ABC):
    """Base importer abstract class"""

    def __init__(self) -> None:
        self.__data = None
        self.__parsed = None

    @abstractmethod
    def load(self, source: str) -> Any:
        """Loading data"""
        pass

    @abstractmethod
    def validate(self, data: Any):
        """Validating data"""
        pass

    @abstractmethod
    def transform(self, data: Any) -> Any:
        """Transforming data"""
        pass

    def save(self, data: Any) -> list[dict[str, Any]]:
        """Save result"""
        self.result = data
        return data

    def import_data(self, source: str):
        """Importing data
        Args:
            source: String representation of the data
        """

        # Data load ( first step )
        try:
            self.__data = self.load(source)
        except Exception as er:
            raise DataLoadError(str(er))

        # Data validation ( second step )
        try:
            self.validate(self.__data)
        except Exception as er:
            raise DataValidationError(str(er))

        # Data transformation ( third step )
        try:
            self.__parsed = self.transform(self.__data)

        except Exception as er:
            raise DataTransformingError(str(er))

        # Data saving ( fourth step )
        try:
            return self.save(self.__parsed)
        except Exception as er:
            raise DataSavingError(str(er))


class CSVImporter(DataImporter):
    def load(self, source):
        return list(csv.DictReader(StringIO(source)))

    def validate(self, data):
        if not data:
            raise ValueError("CSV has no data rows")

    def transform(self, data):
        return data


class JSONImporter(DataImporter):
    def load(self, source):
        return json.loads(source)

    def validate(self, data):
        if not isinstance(data, (dict, list)):
            raise ValueError("JSON must be an object or a list")

    def transform(self, data):
        return [data] if isinstance(data, dict) else data


class XMLImporter(DataImporter):
    def load(self, source):
        return ET.fromstring(source)

    def validate(self, data):
        if not list(data):
            raise ValueError("XML has no records")

    def transform(self, data):
        return [{field.tag: field.text for field in record} for record in data]


csv_text = """name,age
Anna,30
Oleh,25
"""

importer = CSVImporter()
result = importer.import_data(csv_text)

print(result)