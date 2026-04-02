from services.auth_service import login


def test_valid_login():
    result = login("employee1", "emp123")
    assert result["status"] == "success"


def test_invalid_login():
    result = login("employee1", "wrongpass")
    assert result["status"] == "failed"