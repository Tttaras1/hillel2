class InsufficientFundsError(Exception):
    """Raised when a transfer exceeds the available balance."""

    def __init__(self, message: str) -> None:
        """Create the error with a message."""
        self._message = message

    def __str__(self) -> str:
        """Return the error message."""
        return f"Insufficient fund error - {self._message}"


class InvalidAccountError(Exception):
    """Raised when a recipient account invalid."""

    def __init__(self, message: str) -> None:
        """Create the error with a message."""
        self._message = message

    def __str__(self) -> str:
        """Return the error message."""
        return f"Account error - {self._message}"