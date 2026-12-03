from enum import Enum, auto


class PaymentStatus(Enum):
    SUCCESS = auto()
    FAILED = auto()


class PaymentService:
    def __init__(self) -> None:
        self._status = PaymentStatus.SUCCESS

    def process_payment(self, amount: float) -> PaymentStatus:
        print(f"Processing payment for {amount}...")
        return self._status

    def set_payment_status(self, status: PaymentStatus) -> None:
        self._status = status
