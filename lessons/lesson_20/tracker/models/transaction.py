from dataclasses import dataclass, field
from datetime import date

@dataclass
class Transaction:
    category_id: int
    amount: int
    account_id: int
    description: str = ""
    transaction_date: str = field(
        default_factory=lambda: date.today().isoformat()
    )
    id: int | None = None