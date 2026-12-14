import sqlite3

from lessons.lesson_20.tracker.database.connection import get_connection
from lessons.lesson_20.tracker.models.account import User_Account

def create_account(account: User_Account) -> User_Account:
    """Creates a new account"""

    try:
        with get_connection() as connection:
            cursor = connection.execute(
                """
                INSERT INTO accounts (name, currency, initial_balance)
                VALUES (?, ?, ?)
                """,
                (
                    account.name,
                    account.currency,
                    account.initial_balance
                )
            )

            account.id = cursor.lastrowid
            return account

    except sqlite3.Error:
        print("Failed creating account!")
        raise

def get_all_accounts():
    with get_connection() as connection:
        cursor = connection.execute(
            """
                SELECT *
                FROM accounts
            """
        )
        
        return [
            User_Account(
                id=row["id"],
                name=row["name"],
                currency=row["currency"],
                initial_balance=row["initial_balance"]
            )
            for row in cursor.fetchall()
        ]