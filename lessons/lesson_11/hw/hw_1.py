
from enum import Enum
from math import isfinite


class UnknownOperationError(Exception):
    """Raised when the calculator receives an unsupported operation."""


class OperationType(Enum):
    """Supported calculator operations."""

    ADD = "+"
    SUBTRACT = "-"
    MULTIPLY = "*"
    DIVIDE = "/"


def perform_calculation(
    left_operand: float,
    right_operand: float,
    command: OperationType,
) -> float:
    """Calculate and return the result of one operation."""
    match command:
        case OperationType.ADD:
            result = left_operand + right_operand
        case OperationType.SUBTRACT:
            result = left_operand - right_operand
        case OperationType.MULTIPLY:
            result = left_operand * right_operand
        case OperationType.DIVIDE:
            result = left_operand / right_operand
        case _:
            raise UnknownOperationError(command)

    if not isfinite(result):
        raise OverflowError("Calculation result is too large")

    return result


def main() -> None:
    """Run the calculator input loop."""
    while True:
        try:
            left_operand = float(input("Enter first number: "))
            operation_input = input("Enter operation (+, -, *, /): ")

            try:
                operation = OperationType(operation_input)
            except ValueError:
                raise UnknownOperationError(operation_input)

            right_operand = float(input("Enter second number: "))

            result = perform_calculation(
                left_operand,
                right_operand,
                operation,
            )

            print(f"Result: {result}")

        except UnknownOperationError as error:
            print(f"Unknown operation: {error}")

        except ZeroDivisionError:
            print("Error: Cannot divide by zero")

        except ValueError:
            print("Error: Please enter a valid number")

        except OverflowError as error:
            print(f"Overflow error: {error}")

        except KeyboardInterrupt:
            print("\nCalculator terminated.")
            break

        print()


if __name__ == "__main__":
    main()
