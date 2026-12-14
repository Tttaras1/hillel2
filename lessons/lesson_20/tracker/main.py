from datetime import date

from lessons.lesson_20.tracker.database.initialize import initialize_database
from lessons.lesson_20.tracker.enums.enums import Categories
from lessons.lesson_20.tracker.models.account import User_Account
from lessons.lesson_20.tracker.models.transaction import Transaction
from lessons.lesson_20.tracker.repository.accounts_repository import (
    create_account,
    get_all_accounts,
)
from lessons.lesson_20.tracker.repository.transactions_repository import (
    create_transaction,
    delete_transaction,
    filter_transactions,
    filter_transactions_by_date,
    get_category_transaction_counts,
    get_expense_categories_over_amount,
    get_expenses_by_category,
    get_total_balance,
    get_total_expense,
    get_total_income,
    get_transactions,
    update_transaction,
)
from lessons.lesson_20.tracker.utils.export import export_to_csv

WELCOME_TEXT = """
Welcome to the Expense & Income Tracker!

Track your personal finances, manage transactions, and monitor your balance.

Navigation guide:
  1. Add income
  2. Add expense
  3. View all transactions
  4. Edit transaction
  5. Delete transaction
  6. Filter transactions by category
  7. Filter transactions by date
  8. View total income
  9. View total expenses
  10. View current balance
  11. View expenses by category
  12. Count transactions by category
  13. View expense categories above an amount
  14. Export transactions to CSV
  0. Exit application
"""


def get_or_create_account() -> User_Account:
    accounts = get_all_accounts()

    if accounts:
        print("Existing accounts:")
        for account in accounts:
            print(f"  {account.id}. {account.name} ({account.currency})")

        while True:
            selection = input(
                "Enter an account ID to log in, or N to create a new account: "
            ).strip()

            if selection.lower() in {"n", "new"}:
                break

            try:
                account_id = int(selection)
            except ValueError:
                print("Enter a listed account ID or N.")
                continue

            account = next(
                (
                    saved_account
                    for saved_account in accounts
                    if saved_account.id == account_id
                ),
                None,
            )
            if account is not None:
                return account

            print("No account has that ID.")
    else:
        print("No accounts exist yet. Create your first account.")

    name = input("Enter your name: ").strip()
    while not name:
        print("Name cannot be empty.")
        name = input("Enter your name: ").strip()

    currency = input("Enter your currency (for example, EUR): ").strip().upper()
    while not currency:
        print("Currency cannot be empty.")
        currency = input("Enter your currency (for example, EUR): ").strip().upper()

    while True:
        balance_input = input("Enter your initial balance: ").strip()
        try:
            initial_balance = int(balance_input)
        except ValueError:
            print("Enter a whole number for the initial balance.")
            continue

        if initial_balance < 0:
            print("The initial balance cannot be negative.")
            continue
        break

    account = create_account(
        User_Account(
            name=name,
            currency=currency,
            initial_balance=initial_balance,
        )
    )
    print("Account created.")
    return account


def get_account_transactions(account: User_Account) -> list[Transaction]:
    return get_transactions(account.id)


def read_positive_integer(prompt: str) -> int:
    while True:
        try:
            value = int(input(prompt).strip())
        except ValueError:
            print("Enter a whole number greater than zero.")
            continue

        if value > 0:
            return value
        print("Enter a whole number greater than zero.")


def read_transaction_date(prompt: str, allow_today_default: bool = False) -> str:
    while True:
        value = input(prompt).strip()
        if not value and allow_today_default:
            return date.today().isoformat()

        try:
            parsed_date = date.fromisoformat(value)
        except ValueError:
            print("Enter a date in YYYY-MM-DD format.")
            continue

        if parsed_date.isoformat() == value:
            return value
        print("Enter a date in YYYY-MM-DD format.")


def category_type_for_id(category_id: int) -> str:
    try:
        return Categories(category_id).name.title()
    except ValueError:
        return "Unknown"


def print_transactions(
    transactions: list[Transaction],
    account: User_Account,
) -> None:
    if not transactions:
        print("No transactions found.")
        return

    for transaction in transactions:
        category_type = category_type_for_id(transaction.category_id)
        description = transaction.description or "-"
        print(
            f"ID {transaction.id} | {transaction.transaction_date} | "
            f"{category_type} | {transaction.amount} {account.currency} | "
            f"{description}"
        )


def add_transaction(
    account: User_Account,
    category: Categories,
) -> None:
    amount = read_positive_integer("Enter amount: ")
    description = input("Enter description: ").strip()
    transaction_date = read_transaction_date(
        "Enter date (YYYY-MM-DD), or press Enter for today: ",
        allow_today_default=True,
    )

    transaction = Transaction(
        category_id=category.value,
        amount=amount,
        account_id=account.id,
        description=description,
        transaction_date=transaction_date,
    )
    create_transaction(transaction, account.id)
    print(f"{category.name.title()} added.")


def select_account_transaction(account: User_Account) -> Transaction | None:
    transactions = get_account_transactions(account)
    if not transactions:
        print("No transactions found.")
        return None

    print_transactions(transactions, account)
    try:
        transaction_id = int(input("Enter transaction ID: ").strip())
    except ValueError:
        print("Enter a valid transaction ID.")
        return None

    transaction = next(
        (item for item in transactions if item.id == transaction_id),
        None,
    )
    if transaction is None:
        print("No transaction has that ID in this account.")
    return transaction


def edit_transaction(account: User_Account) -> None:
    transaction = select_account_transaction(account)
    if transaction is None:
        return

    amount_text = input(f"Amount [{transaction.amount}]: ").strip()
    amount = transaction.amount
    if amount_text:
        try:
            amount = int(amount_text)
        except ValueError:
            print("Enter a whole number greater than zero.")
            return
        if amount <= 0:
            print("Enter a whole number greater than zero.")
            return

    current_category = category_type_for_id(transaction.category_id)
    category_choice = input(
        f"Category: 1. Income, 2. Expense [current: {current_category}, blank to keep]: "
    ).strip()
    category_id = transaction.category_id
    if category_choice:
        if category_choice == "1":
            category_id = Categories.INCOME.value
        elif category_choice == "2":
            category_id = Categories.EXPENSE.value
        else:
            print("Enter 1, 2, or press Enter to keep the current category.")
            return

    description_text = input(
        f"Description [{transaction.description or '-'}; blank to keep]: "
    ).strip()
    description = description_text or transaction.description

    updated = Transaction(
        id=transaction.id,
        account_id=account.id,
        category_id=category_id,
        amount=amount,
        description=description,
        transaction_date=transaction.transaction_date,
    )
    if update_transaction(updated):
        print("Transaction updated.")
    else:
        print("Transaction was not updated.")


def remove_transaction(account: User_Account) -> None:
    transaction = select_account_transaction(account)
    if transaction is None:
        return

    confirmation = input("Delete this transaction? (y/n): ").strip().lower()
    if confirmation == "y":
        if delete_transaction(transaction.id):
            print("Transaction deleted.")
        else:
            print("Transaction was not deleted.")
    else:
        print("Delete canceled.")


def filter_by_category(account: User_Account) -> None:
    category_choice = input("Select category: 1. Income, 2. Expense: ").strip()
    if category_choice == "1":
        category = Categories.INCOME
    elif category_choice == "2":
        category = Categories.EXPENSE
    else:
        print("Enter 1 for income or 2 for expense.")
        return

    print_transactions(filter_transactions(category, account.id), account)


def filter_by_date(account: User_Account) -> None:
    selected_date = read_transaction_date("Enter date (YYYY-MM-DD): ")
    print_transactions(filter_transactions_by_date(selected_date, account.id), account)


def show_total(account: User_Account, category: Categories) -> None:
    if category == Categories.INCOME:
        total = get_total_income(account.id)
    else:
        total = get_total_expense(account.id)
    print(f"Total {category.name.lower()}: {total} {account.currency}")


def show_balance(account: User_Account) -> None:
    balance = get_total_balance(account.id)
    print(f"Current balance: {balance} {account.currency}")


def show_expenses_by_category(account: User_Account) -> None:
    rows = get_expenses_by_category(account.id)
    if not rows:
        print("No expense transactions found.")
        return

    for row in rows:
        print(f"{row['name']}: {row['total_expenses']} {account.currency}")


def show_category_transaction_counts(account: User_Account) -> None:
    for row in get_category_transaction_counts(account.id):
        print(f"{row['name']}: {row['transaction_count']} transactions")


def show_expense_categories_over_amount(account: User_Account) -> None:
    minimum_amount = read_positive_integer(
        "Show categories with expense totals greater than: "
    )
    rows = get_expense_categories_over_amount(minimum_amount, account.id)
    if not rows:
        print("No expense categories exceed that amount.")
        return

    for row in rows:
        print(f"{row['name']}: {row['total_expenses']} {account.currency}")


def export_transactions(account: User_Account) -> None:
    transactions = get_account_transactions(account)
    if not transactions:
        print("No transactions to export.")
        return

    export_to_csv(transactions)
    print("Transactions exported to CSV. See the tracker artifacts folder.")


def main() -> None:
    initialize_database()
    account = get_or_create_account()
    print(f"\nWelcome, {account.name}!")

    while True:
        print(WELCOME_TEXT)
        choice = input("Select an option: ").strip()

        if choice == "0":
            print("Goodbye!")
            break
        if choice == "1":
            add_transaction(account, Categories.INCOME)
        elif choice == "2":
            add_transaction(account, Categories.EXPENSE)
        elif choice == "3":
            print_transactions(get_account_transactions(account), account)
        elif choice == "4":
            edit_transaction(account)
        elif choice == "5":
            remove_transaction(account)
        elif choice == "6":
            filter_by_category(account)
        elif choice == "7":
            filter_by_date(account)
        elif choice == "8":
            show_total(account, Categories.INCOME)
        elif choice == "9":
            show_total(account, Categories.EXPENSE)
        elif choice == "10":
            show_balance(account)
        elif choice == "11":
            show_expenses_by_category(account)
        elif choice == "12":
            show_category_transaction_counts(account)
        elif choice == "13":
            show_expense_categories_over_amount(account)
        elif choice == "14":
            export_transactions(account)
        else:
            print("Enter a menu option from 0 to 14.")

main()
