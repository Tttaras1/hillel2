from decimal import Decimal
import sqlite3

from lessons.lesson_20.tracker.database.connection import get_connection
from lessons.lesson_20.tracker.enums.enums import Categories
from lessons.lesson_20.tracker.models.account import User_Account
from lessons.lesson_20.tracker.models.transaction import Transaction


def create_transaction(
    transaction: Transaction,
    account_id: int,
) -> None:
    try:
        with get_connection() as connection:
            cursor = connection.execute(
                """
                INSERT into transactions (account_id, category_id, amount, description, transaction_date)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    account_id,
                    transaction.category_id,
                    transaction.amount,
                    transaction.description,
                    transaction.transaction_date,
                ),
            )

            transaction.id = cursor.lastrowid
    except sqlite3.Error:
        print("Failed creating transaction!")
        raise


def get_transactions(user_id: int | None = None) -> list[Transaction]:
    """Return transactions for one account or all accounts.

    This project has no users table, so user_id means the account ID.
    """
    query = "SELECT transactions.* FROM transactions"
    params: tuple = ()

    if user_id is not None:
        query += " WHERE transactions.account_id = ?"
        params = (user_id,)

    query += " ORDER BY transactions.transaction_date DESC, transactions.id DESC"

    try:
        with get_connection() as connection:
            cursor = connection.execute(query, params)

            return [
                Transaction(
                    id=row["id"],
                    account_id=row["account_id"],
                    category_id=row["category_id"],
                    amount=row["amount"],
                    description=row["description"],
                    transaction_date=row["transaction_date"]
                )
                for row in cursor.fetchall()
            ]

    except sqlite3.Error:
        print("Error while trying to get list of transactions")
        raise


def update_transaction(transaction: Transaction) -> bool:
    """Edit transaction with a given id"""

    if transaction.id is None:
        raise ValueError("Transaction id was not provided!")

    try:
        with get_connection() as connection:
            cursor = connection.execute(
                """
                UPDATE transactions
                set category_id = ?,
                    amount = ?,
                    description = ?
                WHERE id = ?
                """,
                (transaction.category_id, transaction.amount, transaction.description, transaction.id)
            )
            
            return cursor.rowcount > 0
    except sqlite3.Error:
        print("Error while trying to edit a transaction!")
        raise

def delete_transaction(transaction_id: int) -> bool:
    """Deletes transaction with a given id or Transaction class"""

    if transaction_id is None:
        raise ValueError("Transaction id is missing!")
    
    try:
        with get_connection() as connection:
            cursor = connection.execute(
                """
                DELETE FROM transactions
                WHERE id = ?
                """,
                (transaction_id, )
            )
            
            return cursor.rowcount > 0
    except sqlite3.Error:
        print("Error while trying to delete a transaction!")
        raise
    
def filter_transactions(
    transaction_category: Categories,
    user_id: int | None = None,
) -> list[Transaction]:
    """Return transactions for a category and, optionally, one account."""
    if transaction_category is None:
        raise ValueError("Category is missing!")

    query = "SELECT * FROM transactions WHERE category_id = ?"
    params: tuple = (transaction_category.value,)
    if user_id is not None:
        query += " AND account_id = ?"
        params += (user_id,)
    query += " ORDER BY transaction_date DESC, id DESC"

    with get_connection() as connection:
        cursor = connection.execute(query, params)
        return [
            Transaction(
                id=row["id"],
                account_id=row["account_id"],
                category_id=row["category_id"],
                amount=row["amount"],
                description=row["description"],
                transaction_date=row["transaction_date"],
            )
            for row in cursor.fetchall()
        ]


def filter_transactions_by_date(
    transaction_date: str,
    user_id: int | None = None,
) -> list[Transaction]:
    """Return transactions for a date and, optionally, one account."""
    query = "SELECT * FROM transactions WHERE transaction_date = ?"
    params: tuple = (transaction_date,)
    if user_id is not None:
        query += " AND account_id = ?"
        params += (user_id,)
    query += " ORDER BY transaction_date DESC, id DESC"

    with get_connection() as connection:
        cursor = connection.execute(query, params)
        return [
            Transaction(
                id=row["id"],
                account_id=row["account_id"],
                category_id=row["category_id"],
                amount=row["amount"],
                description=row["description"],
                transaction_date=row["transaction_date"],
            )
            for row in cursor.fetchall()
        ]


def get_expenses_by_category(account_id: int | None = None) -> list[sqlite3.Row]:
    """Return expense totals for each category, from highest to lowest."""
    query = """
        SELECT categories.id, categories.name,
               SUM(transactions.amount) AS total_expenses
        FROM categories
        INNER JOIN transactions
            ON transactions.category_id = categories.id
        WHERE categories.type = 'expense'
    """
    params: tuple = ()
    if account_id is not None:
        query += " AND transactions.account_id = ?"
        params = (account_id,)
    query += """
        GROUP BY categories.id, categories.name
        ORDER BY total_expenses DESC, categories.name
    """

    with get_connection() as connection:
        return connection.execute(query, params).fetchall()


def get_category_transaction_counts(
    account_id: int | None = None,
) -> list[sqlite3.Row]:
    """Return a transaction count for every category, including empty ones."""
    query = """
        SELECT categories.id, categories.name, COUNT(transactions.id) AS transaction_count
        FROM categories
        LEFT JOIN transactions
            ON transactions.category_id = categories.id
    """
    params: tuple = ()
    if account_id is not None:
        query += " AND transactions.account_id = ?"
        params = (account_id,)
    query += " GROUP BY categories.id, categories.name ORDER BY categories.name"

    with get_connection() as connection:
        return connection.execute(query, params).fetchall()


def get_expense_categories_over_amount(
    minimum_amount: int,
    account_id: int | None = None,
) -> list[sqlite3.Row]:
    """Return expense categories whose total is above a threshold."""
    query = """
        SELECT categories.id, categories.name,
               SUM(transactions.amount) AS total_expenses
        FROM categories
        INNER JOIN transactions
            ON transactions.category_id = categories.id
        WHERE categories.type = 'expense'
    """
    params: tuple = ()
    if account_id is not None:
        query += " AND transactions.account_id = ?"
        params = (account_id,)
    query += " GROUP BY categories.id, categories.name HAVING SUM(transactions.amount) > ?"
    query += " ORDER BY total_expenses DESC, categories.name"
    params += (minimum_amount,)

    with get_connection() as connection:
        return connection.execute(query, params).fetchall()

def _get_category_total(
    category: Categories,
    account_id: int | None = None,
) -> int:
    query = """
        SELECT COALESCE(SUM(amount), 0)
        FROM transactions
        WHERE category_id = ?
    """
    params = [category.value]

    if account_id is not None:
        query += " AND account_id = ?"
        params.append(account_id)

    with get_connection() as connection:
        cursor = connection.execute(query, params)
        return cursor.fetchone()[0]


def get_total_income(account_id: int | None = None) -> int:
    """Return income for one account or for all accounts."""
    return _get_category_total(Categories.INCOME, account_id)


def get_total_expense(account_id: int | None = None) -> int:
    """Return expenses for one account or for all accounts."""
    return _get_category_total(Categories.EXPENSE, account_id)


def get_total_balance(account_id: int | None = None) -> int:
    """Return the balance for one account or for all accounts."""
    with get_connection() as connection:
        if account_id is None:
            cursor = connection.execute(
                "SELECT COALESCE(SUM(initial_balance), 0) FROM accounts"
            )
            initial_balance = cursor.fetchone()[0]
        else:
            cursor = connection.execute(
                "SELECT initial_balance FROM accounts WHERE id = ?",
                (account_id,),
            )
            account = cursor.fetchone()
            if account is None:
                raise ValueError(f"No account found with id {account_id}.")
            initial_balance = account["initial_balance"]

    return (
        initial_balance
        + get_total_income(account_id)
        - get_total_expense(account_id)
    )
