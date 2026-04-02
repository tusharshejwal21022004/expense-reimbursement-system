from services.auth_service import login
from services.expense_service import submit_expense

login_result = login("employee1", "emp123")
print(login_result)

expense_result = submit_expense("Travel", 500, "2026-04-02", "bill.jpg")
print(expense_result)