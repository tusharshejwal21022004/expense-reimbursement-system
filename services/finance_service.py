from services.expense_service import expenses


def process_payment(expense_id):
    for expense in expenses:
        if expense.expense_id == expense_id:
            if expense.status == "Approved":
                expense.status = "Paid"
                return {
                    "status": "success",
                    "message": "Reimbursement processed successfully",
                    "expense": expense.to_dict()
                }

            return {
                "status": "failed",
                "message": "Expense must be approved before payment"
            }

    return {
        "status": "failed",
        "message": "Expense not found"
    }