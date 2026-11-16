
class InsufficientFundsException(Exception):
    """Raised when an account does not have enough money."""

    def __init__(
        self,
        required_amount: float,
        current_balance: float,
        currency: str = "USD",
        transaction_type: str = "withdrawal",
    ) -> None:
        """Store transaction details and create an error message."""
        self.required_amount = required_amount
        self.current_balance = current_balance
        self.currency = currency
        self.transaction_type = transaction_type

        super().__init__(
            f"Insufficient funds for {transaction_type}. "
            f"Required: {required_amount} {currency}, "
            f"available: {current_balance} {currency}"
        )


class BankAccount:
    """Store a balance and process withdrawals."""

    def __init__(
        self,
        balance: float,
        currency: str = "USD",
    ) -> None:
        """Create an account with a balance and currency."""
        self.balance = balance
        self.currency = currency

    def perform_transaction(
        self,
        amount: float,
        transaction_type: str = "withdrawal",
    ) -> None:
        """Withdraw an amount or raise an error if it is invalid."""
        if amount <= 0:
            raise ValueError("Transaction amount must be positive")

        if amount > self.balance:
            raise InsufficientFundsException(
                required_amount=amount,
                current_balance=self.balance,
                currency=self.currency,
                transaction_type=transaction_type,
            )

        self.balance -= amount

        print(
            f"Transaction successful: "
            f"{amount} {self.currency}"
        )
        print(f"Remaining balance: {self.balance} {self.currency}")


# Account simulation
account = BankAccount(
    balance=float("100.00"),
    currency="EUR",
)

try:
    account.perform_transaction(
        amount=float("150.00"),
        transaction_type="purchase",
    )

except InsufficientFundsException as error:
    print("Transaction declined!")
    print(error)
    print(
        f"Missing funds: "
        f"{error.required_amount - error.current_balance} "
        f"{error.currency}"
    )

except ValueError as error:
    print(f"Invalid transaction: {error}")
