from services.expense_service import submit_expense
from services.manager_service import approve_expense, reject_expense


def test_approve_expense():
    submit_expense("Travel", 500, "2026-04-02", "bill.jpg")
    result = approve_expense(1)
    assert result["status"] == "success"


def test_reject_expense():
    submit_expense("Food", 300, "2026-04-02", "bill2.jpg")
    result = reject_expense(2)
    assert result["status"] == "success"