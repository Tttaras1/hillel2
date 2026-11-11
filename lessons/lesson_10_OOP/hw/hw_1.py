class BankAccount:
    """
    Class for managing user's account and do manipulations with it

    Attributes:
        owner: Name of the owner
        balance: Balance
        account_number: Account id
    """

    def __init__(self, owner: str, account_number: float) -> None:
        """Initializes a new BankAccount instance

        Args:
            owner: Name of the owner
            balance: Balance
            account_number: Account id
        """

        self.__balance = 0
        self.owner = owner
        self.account_number = account_number

    def deposit(self, amount: float) -> None:
        """Deposits a specified amount into the account.

        Args:
            amount: The amount to deposit (must be greater than 0).

        Raises:
            ValueError: If the deposit amount is less than or equal to zero.
        """

        if amount <= 0:
            raise ValueError("Deposit amount must be positive")

        self.__balance += amount

    def withdraw(self, amount: float) -> None:
        """Withdraws a specified amount of money from the account.

        Args:
            amount: The amount to withdraw.

        Raises:
            ValueError: If the withdrawal amount is less than or equal to zero.
            ValueError: If the withdrawal amount more then accounts balance

        """
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")

        if amount > self.__balance:
            raise ValueError("Withdrawal amount exceeds account balance")

        self._change_balance(-amount)

    def transfer(self, other_account: BankAccount, amount: float) -> None:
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

        self.withdraw(amount)
        other_account.deposit(amount)

    def get_balance(self) -> float:
        """Returns the current account balance."""
        return self.__balance

    def __str__(self) -> str:
        """Magic method for getting string representation of the bank account"""
        return (
            f"{self.__class__.__name__} for {self.owner} "
            f"account with id {self.account_number}, "
            f"balance: {self.get_balance()}"
        )

    def __repr__(self) -> str:
        """Magic method for getting string representation in a sequence"""
        return (
            f"{self.__class__.__name__}("
            f"owner={self.owner!r}, "
            f"account_number={self.account_number!r}, "
            f"balance={self.get_balance()!r})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.account_number == other.account_number

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.get_balance() < other.get_balance()

    def _change_balance(self, amount: float) -> None:
        """Changes balance without validation

        Args:
            amount: Amount to change
        """
        self.__balance += amount


class SavingsAccount(BankAccount):
    def __init__(
        self,
        owner: str,
        account_number: int,
        interest_rate: float,
    ) -> None:
        super().__init__(owner, account_number)

        if interest_rate < 0:
            raise ValueError("Interest rate cannot be negative")

        self.interest_rate = interest_rate

    def add_interest(self) -> None:
        """Accrues interes over some period."""
        interest = self.get_balance() * self.interest_rate / 100
        self.deposit(interest)


class BusinessAccount(BankAccount):
    def __init__(
        self,
        owner: str,
        account_number: int,
        credit_limit: float,
    ) -> None:
        super().__init__(owner, account_number)

        self.credit_limit = credit_limit

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.get_balance() + self.credit_limit:
            raise ValueError("Withdrawal exceeds available balance and credit")
        self._change_balance(-amount)
        
        
# Створюємо два звичайні рахунки, накопичувальний і бізнес-рахунок
account1 = BankAccount("Anna", 1001)
account2 = BankAccount("Oleh", 1002)
savings = SavingsAccount("Maria", 1003, interest_rate=5)
business = BusinessAccount("My company", 1004, credit_limit=500)

# Поповнюємо рахунки
account1.deposit(1000)
account2.deposit(300)
savings.deposit(2000)

# Знімаємо кошти
account1.withdraw(100)

# Переказуємо гроші
account1.transfer(account2, 200)

# Нараховуємо відсотки
savings.add_interest()

# Бізнес-рахунок використовує кредитний ліміт
business.withdraw(400)

# Виводимо інформацію про рахунки
print(account1)
print(account2)
print(savings)
print(business)

# Перевіряємо порівняння:
# == порівнює номери рахунків, < порівнює баланси
print("Номери рахунків однакові:", account1 == account2)
print("Баланс першого менший:", account1 < account2)

# Демонструємо помилки
try:
    account1.deposit(-50)
except ValueError as error:
    print("Помилка поповнення:", error)

try:
    account1.withdraw(10_000)
except ValueError as error:
    print("Помилка зняття:", error)

try:
    account1.transfer(account1, 50)
except ValueError as error:
    print("Помилка переказу:", error)

try:
    business.withdraw(200)  # перевищить доступний кредит
except ValueError as error:
    print("Помилка бізнес-рахунку:", error)
