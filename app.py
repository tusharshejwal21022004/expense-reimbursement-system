from services.auth_service import login
from services.expense_service import submit_expense
from services.manager_service import approve_expense
from services.finance_service import process_payment
from services.notification_service import send_notification


def run_system():
    login_result = login("employee1", "emp123")
    print("Login Result:", login_result)

    expense_result = submit_expense("Travel", 500, "2026-04-02", "bill.jpg")
    print("Expense Submission:", expense_result)

    approval_result = approve_expense(1)
    print("Manager Approval:", approval_result)

    payment_result = process_payment(1)
    print("Finance Payment:", payment_result)

    notification_result = send_notification("Expense reimbursement completed")
    print("Notification:", notification_result)


if __name__ == "__main__":
    run_system()