from dataclasses import dataclass

@dataclass
class User_Account:
    name: str
    currency: str
    initial_balance: int = 0
    id: int | None = None