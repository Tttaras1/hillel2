class InsufficientFundsError(Exception):

    def __init__(self, message):
        self._message = message

    def __str__(self):
        return f"Insufficient fund error - {self._message}"


class InvalidAccountError(Exception):
    def __init__(self, message):
        self._message = message

    def __str__(self):
        return f"Account error - {self._message}"


def transfer_funds(
    sender_balance: float, recipient_account: str | float, amount: float
):
    if isinstance(recipient_account, str) and not recipient_account.isdigit():
        raise InvalidAccountError("Acctount number should contain digits only")

    try:
        amount = float(amount)
    except ValueError:
        raise InsufficientFundsError("Amount should be number")

    if len(str(recipient_account)) != 8:
        raise InvalidAccountError("Acctoun should have 8 numbers")

    resulting_balance = sender_balance - amount

    if resulting_balance < 0:
        raise InsufficientFundsError(
            "Sending amount should be less or equal to sender balance"
        )


transfer_funds(100, 12345678, 2)
