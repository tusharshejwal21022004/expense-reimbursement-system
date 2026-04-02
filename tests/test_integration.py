from services.auth_service import login
from services.expense_service import submit_expense
from services.manager_service import approve_expense
from services.finance_service import process_payment


def test_full_flow():
    login_result = login("employee1", "emp123")
    assert login_result["status"] == "success"

    expense_result = submit_expense("Travel", 500, "2026-04-02", "bill.jpg")
    assert expense_result["status"] == "success"

    approval_result = approve_expense(1)
    assert approval_result["status"] == "success"

    payment_result = process_payment(1)
    assert payment_result["status"] == "success"