from services.expense_service import submit_expense


def test_valid_expense():
    result = submit_expense("Travel", 500, "2026-04-02", "bill.jpg")
    assert result["status"] == "success"


def test_invalid_expense():
    result = submit_expense("Food", -100, "2026-04-02", "bill.jpg")
    assert result["status"] == "failed"