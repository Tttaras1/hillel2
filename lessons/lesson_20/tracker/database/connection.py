import sqlite3
from lessons.lesson_20.tracker.utils.root_dir import ROOT_DIR
from contextlib import contextmanager

DATABASE_PATH = ROOT_DIR / "database" / "database.db"


@contextmanager
def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.execute("PRAGMA foreign_keys = ON")
    connection.row_factory = sqlite3.Row

    try:
        yield connection
        connection.commit()
    except BaseException:
        connection.rollback()
        raise
    finally:
        connection.close()
