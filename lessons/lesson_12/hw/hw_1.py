from abc import ABC, abstractmethod
from decimal import Decimal


class Payment(ABC):
    """Describe the information and actions every payment must provide."""

    @abstractmethod
    def get_amount(self) -> Decimal:
        """Return the payment amount."""
        pass

    @abstractmethod
    def get_description(self) -> str:
        """Return a short description of the payment."""
        pass

    @abstractmethod
    def process(self) -> None:
        """Process the payment."""
        pass


class BasicPayment(Payment):
    """A payment with a fixed amount and description."""

    def __init__(self, amount: Decimal, description: str) -> None:
        """Create a payment with the given amount and description."""
        self._amount = amount
        self._description = description

    def get_amount(self) -> Decimal:
        """Return the payment amount."""
        return self._amount

    def get_description(self) -> str:
        """Return the payment description."""
        return self._description

    def process(self) -> None:
        """Print a message showing that the payment is being processed."""
        print(f"Processing base payment: {self._amount}")


class PaymentDecorator(Payment):
    """Base class for objects that add behavior to a payment."""

    def __init__(self, payment: Payment) -> None:
        """Wrap the payment that this decorator will extend."""
        self._payment = payment

    def get_amount(self) -> Decimal:
        """Return the wrapped payment's amount."""
        return self._payment.get_amount()

    def get_description(self) -> str:
        """Return the wrapped payment's description."""
        return self._payment.get_description()

    def process(self) -> None:
        """Process the wrapped payment."""
        self._payment.process()


class ComissionDecorator(PaymentDecorator):
    """Add a percentage commission to the payment amount."""

    def __init__(self, payment: Payment, commission: Decimal) -> None:
        """Create a decorator with a commission such as Decimal("0.02")."""
        super().__init__(payment)
        self._commission = commission

    def get_amount(self) -> Decimal:
        """Return the amount after adding the commission."""
        return super().get_amount() * (Decimal("1") + self._commission)


class TaxDecorator(PaymentDecorator):
    """Add a percentage tax to the payment amount."""

    def __init__(self, payment: Payment, tax_rate: Decimal) -> None:
        """Create a decorator with a tax rate such as Decimal("0.05")."""
        super().__init__(payment)
        self._tax_rate = tax_rate

    def get_amount(self) -> Decimal:
        """Return the amount after adding the tax."""
        return super().get_amount() * (Decimal("1") + self._tax_rate)


class InsuranceDecorator(PaymentDecorator):
    """Add a fixed insurance cost to the payment amount."""

    def __init__(self, payment: Payment, insurance_cost: Decimal) -> None:
        """Create a decorator with the insurance cost to add."""
        super().__init__(payment)
        self._insurance_cost = insurance_cost

    def get_amount(self) -> Decimal:
        """Return the amount after adding the insurance cost."""
        return super().get_amount() + self._insurance_cost


class LoggingDecorator(PaymentDecorator):
    """Print a message before processing the wrapped payment."""

    def __init__(self, payment: Payment, message: str) -> None:
        """Create a decorator with the message to print."""
        super().__init__(payment)
        self._message = message

    def process(self) -> None:
        """Print the log message, then process the wrapped payment."""
        print(f"[INFO] {self._message}")
        super().process()


class NotificationDecorator(PaymentDecorator):
    """Print a notification after processing the wrapped payment."""

    def __init__(self, payment: Payment, recipient: str) -> None:
        """Create a decorator with the notification recipient."""
        super().__init__(payment)
        self._recipient = recipient

    def process(self) -> None:
        """Process the payment and print its final amount and recipient."""
        super().process()
        print(
            f"Notification sent to {self._recipient}. "
            f"Final amount: {self.get_amount()}"
        )


payment_reordered = BasicPayment(Decimal("1000"), "Laptop purchase")

payment_reordered = InsuranceDecorator(payment_reordered, Decimal("20"))
payment_reordered = ComissionDecorator(payment_reordered, Decimal("0.02"))
payment_reordered = TaxDecorator(payment_reordered, Decimal("0.05"))
payment_reordered = LoggingDecorator(payment_reordered, "Processing laptop purchase")
payment_reordered = NotificationDecorator(payment_reordered, "tttaras1@gmail.com")

print(f"Reordered amount: {payment_reordered.get_amount()} UAH")
payment_reordered.process()

payment = BasicPayment(Decimal("1000"), "Laptop")

payment_1 = ComissionDecorator(payment, Decimal("0.02"))
payment_2 = TaxDecorator(payment, Decimal("0.05"))
payment_3 = InsuranceDecorator(payment, Decimal("20"))

print(payment.get_amount())    # 1000
print(payment_1.get_amount())  # 1020
print(payment_2.get_amount())  # 1050
print(payment_3.get_amount())  # 1020
