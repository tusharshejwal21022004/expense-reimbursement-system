def approve_expense(expense_id):
    return {
        "status": "Approved",
        "expense_id": expense_id
    }


def reject_expense(expense_id):
    if expense_id <= 0:
        return {
            "status": "failed",
            "message": "Expense not found"
        }

    return {
        "status": "Rejected",
        "expense_id": expense_id
    }