import pytest
from app.expense import Expense


def test_valid_expense():
    expense = Expense(500, "Food", "Lunch", "2026-12-12")
    assert expense.validate() is True


def test_invalid_amount():
    expense = Expense(0, "Food", "Lunch", "2026-12-12")

    with pytest.raises(ValueError):
        expense.validate()


def test_empty_category():
    expense = Expense(500, "", "Lunch", "2026-12-12")

    with pytest.raises(ValueError):
        expense.validate()