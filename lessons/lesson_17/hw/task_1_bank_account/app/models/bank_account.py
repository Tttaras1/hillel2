from decimal import Decimal
from enum import Enum, auto

from ..errors.bank_error import InvalidAccountError


class OperationType(Enum):
    TRANSFER = auto()
    WITHDRAWAL = auto()
    DEPOSIT = auto()


class Transaction:
    def __init__(
        self,
        operation_type: OperationType,
        target_account: BankAccount | None,
        amount: Decimal,
    ):
        self.operation_type = operation_type
        self.target_account = target_account
        self.amount = amount

    def __eq__(self, other):
        if not isinstance(other, Transaction):
            return NotImplemented

        return (
            self.operation_type == other.operation_type
            and self.target_account is other.target_account
            and self.amount == other.amount
        )


class BankAccount:
    """
    Class for managing user's account and do manipulations with it

    Attributes:
        owner: Name of the owner
        balance: Balance
        account_number: Account id
    """

    def __init__(self, owner: str, initial_balance=Decimal(0)) -> None:
        """Initializes a new BankAccount instance

        Args:
            owner: Name of the owner
            initial_balance: Balance
        """
        if initial_balance < 0:
            raise InvalidAccountError("Initial balance can\t be negative!")

        if owner in ["", None]:
            raise InvalidAccountError("Owner name is required!")

        self._owner = owner
        self.__balance: Decimal = initial_balance
        self.__transition_history: list[Transaction] = []

    def deposit(self, amount: Decimal):
        """Deposits a specified amount into the account.

        Args:
            amount: The amount to deposit (must be greater than 0).

        Raises:
            ValueError: If the deposit amount is less than or equal to zero.
        """

        if amount <= 0:
            raise ValueError("Deposit amount must be positive")

        self.__balance += amount
        self.add_transaction_history(Transaction(OperationType.DEPOSIT, None, amount))

    def _validate_withdrawal(self, amount: Decimal):
        """Validates possibility to withdrawal from current account
        Args:
            amount: Amount to withdrawal

        Raises:
            ValueError: If the withdrawal amount is less than or equal to zero.
            ValueError: If the withdrawal amount more then accounts balance
        """

        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")

        if amount > self.__balance:
            raise ValueError("Withdrawal amount exceeds account balance")

    def withdraw(self, amount: Decimal):
        """Withdraws a specified amount of money from the account.

        Args:
            amount: The amount to withdraw.

        """
        self._validate_withdrawal(amount)

        self._change_balance(-amount)
        self.add_transaction_history(
            Transaction(OperationType.WITHDRAWAL, None, amount)
        )

    def transfer(self, other_account: BankAccount, amount: Decimal) -> None:
        """Transfers a specified amount of money to another account
        Args:
            other_account: Account where transfer money to
            amount: The amount to transfer.

        Raises:
            ValueError: If the amount is less than or equal to zero.
            ValueError: If other_account the same account
        """

        if other_account is self:
            raise ValueError("Cannot transfer to the same account")

        self._validate_withdrawal(amount)
        self._change_balance(-amount)

        other_account._change_balance(amount)

        self.add_transaction_history(
            Transaction(OperationType.TRANSFER, other_account, -amount)
        )

        other_account.add_transaction_history(
            Transaction(OperationType.TRANSFER, other_account, amount)
        )

    def get_balance(self) -> Decimal:
        """Returns the current account balance."""
        return self.__balance

    def get_transaction_history(self):
        return self.__transition_history.copy()

    def add_transaction_history(self, transaction: Transaction) -> None:
        """Adds a transaction to the history
        Args:
            transaction: Transaction class"""
        self.__transition_history.append(transaction)

    def _change_balance(self, amount: Decimal) -> None:
        """Changes balance without validation

        Args:
            amount: Amount to change
        """
        self.__balance += amount
