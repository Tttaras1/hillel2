import sqlite3

from lessons.lesson_20.tracker.database.connection import get_connection


def get_all_categories() -> list[sqlite3.Row]:
    """Returns all categories"""

    with get_connection() as connection:
        cursor = connection.execute(
            """
            SELECT id, name, type
            FROM categories
            """
        )

        return cursor.fetchall()