from abc import ABC, abstractmethod

# Read dundr methods

class myClass:
    pass


mc = myClass()
print(mc)


class PaymentGateway(ABC):
    @abstractmethod
    def authenticate(self) -> bool:
        """some description"""
        pass

    @abstractmethod
    def process_payment(self, amount: float) -> str:
        pass

    def log_transaction(self, amount: float) -> None:
        print(f"[AUDIT LOG]: Initialized payment at {amount}")


# pg = PaymentGateway() TYPEERROR


class StripeGateway(PaymentGateway):
    def authenticate(self) -> bool:
        print("Authentication in Stripe with the help of secret key")
        return True

    def process_payment(self, amount: float) -> str:
        self.log_transaction(amount)
        if self.authenticate():
            return f"Success"
        raise ConnectionError("Failed")


class BankAccount:
    def __init__(self):
        self.balance = None
        self.owner = None

    def start_account(self, owner: str, initial_balance: int) -> None:
        self.owner = owner
        self.balance = initial_balance

    def print_info(self) -> None:
        print(f"Owner: {self.owner}")


ba1 = BankAccount()
ba1.start_account(owner="Bob", initial_balance=100)
ba1.print_info()

print("------------------------")


class BankAccount1:
    def __init__(self, owner: str, initial_balance: int) -> None:
        self.owner = owner
        self.balance = initial_balance

    def __str__(self) -> str:
        return f"Owner: {self.owner}"


ba1 = BankAccount1(owner="Bob", initial_balance=100)
print(ba1)
