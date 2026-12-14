import sqlite3

from lessons.lesson_20.tracker.database.connection import get_connection
from lessons.lesson_20.tracker.utils.root_dir import ROOT_DIR


def initialize_database():
    schema_path = ROOT_DIR / "database" / "schema.sql"

    with schema_path.open("r", encoding="utf-8") as schema_file:
        initial_schema = schema_file.read()

    with get_connection() as connection:
        connection.executescript(initial_schema)
