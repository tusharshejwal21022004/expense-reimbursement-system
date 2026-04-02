from services.expense_service import submit_expense
from services.manager_service import approve_expense
from services.finance_service import process_payment


def test_process_payment():
    submit_expense("Travel", 700, "2026-04-02", "bill3.jpg")
    approve_expense(1)
    result = process_payment(1)
    assert result["status"] == "success"