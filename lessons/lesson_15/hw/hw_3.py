# 3. Data Processing

# Реалізувати:

# імпорт користувачів із JSON;
# експорт користувачів у CSV;
# читання CSV;
# фільтрацію користувачів за певними параметрами.

import csv
import json
import os
from typing import Any

FilePath = str | os.PathLike[str]
User = dict[str, object]


def import_JSON(path: FilePath) -> list[User] | None:
    """Load users from a JSON file and return them as dictionaries."""
    try:
        with open(path, "r", encoding="utf-8") as json_file:
            data: Any = json.load(json_file)
    except json.JSONDecodeError as error:
        print(f"Invalid JSON in {path}: {error}")
        return None

    if not isinstance(data, list) or not all(isinstance(user, dict) for user in data):
        raise ValueError("JSON must contain a list of user objects.")

    return data


def export_csv(path: FilePath, data: list[User]) -> None:
    """Write user dictionaries to a CSV file with a header row."""
    columns = list(dict.fromkeys(key for user in data for key in user))

    with open(path, "w", newline="", encoding="utf-8") as csv_file:
        if not columns:
            return

        writer = csv.DictWriter(csv_file, fieldnames=columns)
        writer.writeheader()
        writer.writerows(data)


def read_csv(path: FilePath) -> list[dict[str, str]]:
    """Read a CSV file and return its rows as dictionaries of strings."""
    with open(path, "r", newline="", encoding="utf-8") as csv_file:
        return list(csv.DictReader(csv_file))


def filter_users(data: list[User], **criteria: object) -> list[User]:
    """Return users whose fields match every supplied criterion."""
    return [
        user
        for user in data
        if all(
            user.get(key) == value
            for key, value in criteria.items()
        )
    ]
