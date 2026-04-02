from services.notification_service import send_notification


def test_send_notification():
    result = send_notification("Expense approved successfully")
    assert result["status"] == "success"