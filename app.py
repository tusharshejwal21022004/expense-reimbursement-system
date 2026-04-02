from services.auth_service import login
from services.expense_service import submit_expense
from services.manager_service import approve_expense
from services.finance_service import process_payment
from services.notification_service import send_notification

login_result = login("employee1", "emp123")
print(login_result)

expense_result = submit_expense("Travel", 500, "2026-04-02", "bill.jpg")
print(expense_result)

approval_result = approve_expense(1)
print(approval_result)

payment_result = process_payment(1)
print(payment_result)

notification_result = send_notification("Expense reimbursement completed")
print(notification_result)