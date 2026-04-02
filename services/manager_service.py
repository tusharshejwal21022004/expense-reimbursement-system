from services.expense_service import expenses


def approve_expense(expense_id):
    for expense in expenses:
        if expense.expense_id == expense_id:
            expense.status = "Approved"
            return {
                "status": "success",
                "message": "Expense approved successfully",
                "expense": expense.to_dict()
            }

    return {
        "status": "failed",
        "message": "Expense not found"
    }


def reject_expense(expense_id):
    for expense in expenses:
        if expense.expense_id == expense_id:
            expense.status = "Rejected"
            return {
                "status": "success",
                "message": "Expense rejected successfully",
                "expense": expense.to_dict()
            }

    return {
        "status": "failed",
        "message": "Expense not found"
    }