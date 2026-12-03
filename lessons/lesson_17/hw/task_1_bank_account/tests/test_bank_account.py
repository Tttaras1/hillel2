import pytest

from ..app.errors.bank_error import InvalidAccountError
from ..app.models.bank_account import (
    BankAccount,
    OperationType,
    Transaction,
)


@pytest.fixture
def bank_accounts() -> tuple[BankAccount, BankAccount]:
    return BankAccount("First_acc"), BankAccount("Second_acc")


def test_account_creation(bank_accounts):
    first_acc, second_acc = bank_accounts

    assert first_acc is not second_acc


def test_account_withdrawal(bank_accounts):
    acc, _ = bank_accounts

    with pytest.raises(ValueError, match="Withdrawal amount exceeds account balance"):
        acc.withdraw(10)


def test_account_withdrawal_negative(bank_accounts):
    acc, _ = bank_accounts

    with pytest.raises(ValueError, match="Withdrawal amount must be positive"):
        acc.withdraw(-10)


def test_account_deposit(bank_accounts):
    acc, _ = bank_accounts

    acc.deposit(10)

    assert acc.get_balance() == 10


def test_account_deposit_negative(bank_accounts):
    acc, _ = bank_accounts

    with pytest.raises(ValueError, match="Deposit amount must be positive"):
        acc.deposit(-10)


def test_account_should_transfer_and_update_balances(bank_accounts):
    acc1, acc2 = bank_accounts

    acc1.deposit(100)
    acc2.deposit(100)
    acc1.transfer(acc2, 50)

    assert acc1.get_balance() == 50
    assert acc2.get_balance() == 150


def test_account_transaction_history(bank_accounts):
    acc1, acc2 = bank_accounts

    acc1.deposit(100)
    acc2.deposit(100)
    acc1.transfer(acc2, 50)

    assert acc1.get_transaction_history() == [
        Transaction(OperationType.DEPOSIT, None, 100),
        Transaction(OperationType.TRANSFER, acc2, -50),
    ]


@pytest.mark.parametrize("amount", [0, -1])
def test_account_deposit_rejects_boundary_amounts(bank_accounts, amount):
    acc, _ = bank_accounts

    with pytest.raises(ValueError, match="Deposit amount must be positive"):
        acc.deposit(amount)


def test_account_deposit_accepts_smallest_positive_integer(bank_accounts):
    acc, _ = bank_accounts

    acc.deposit(1)

    assert acc.get_balance() == 1


def test_account_withdrawal_at_balance_boundary(bank_accounts):
    acc, _ = bank_accounts
    acc.deposit(10)

    acc.withdraw(10)

    assert acc.get_balance() == 0


def test_account_withdrawal_above_balance_boundary(bank_accounts):
    acc, _ = bank_accounts
    acc.deposit(10)

    with pytest.raises(ValueError, match="Withdrawal amount exceeds account balance"):
        acc.withdraw(11)


def test_account_transfer_at_balance_boundary(bank_accounts):
    acc1, acc2 = bank_accounts
    acc1.deposit(10)

    acc1.transfer(acc2, 10)

    assert acc1.get_balance() == 0
    assert acc2.get_balance() == 10


def test_account_transfer_above_balance_boundary(bank_accounts):
    acc1, acc2 = bank_accounts
    acc1.deposit(10)

    with pytest.raises(ValueError, match="Withdrawal amount exceeds account balance"):
        acc1.transfer(acc2, 11)


@pytest.mark.parametrize("owner", ["", None])
def test_account_rejects_missing_owner(owner):
    with pytest.raises(InvalidAccountError, match="Owner name is required"):
        BankAccount(owner)


def test_account_rejects_negative_initial_balance():
    with pytest.raises(InvalidAccountError, match="negative"):
        BankAccount("Account", -1)


def test_account_withdrawal_zero_amount(bank_accounts):
    acc, _ = bank_accounts
    acc.deposit(10)

    with pytest.raises(ValueError, match="Withdrawal amount must be positive"):
        acc.withdraw(0)


def test_account_cannot_transfer_to_itself(bank_accounts):
    acc, _ = bank_accounts
    acc.deposit(10)

    with pytest.raises(ValueError, match="Cannot transfer to the same account"):
        acc.transfer(acc, 1)


def test_account_transfer_zero_amount(bank_accounts):
    acc1, acc2 = bank_accounts
    acc1.deposit(10)

    with pytest.raises(ValueError, match="Withdrawal amount must be positive"):
        acc1.transfer(acc2, 0)
