from enum import Enum, auto


class OrderStatus(Enum):
    CONFIRMED = auto()
    PAYMENT_FAILED = auto()
