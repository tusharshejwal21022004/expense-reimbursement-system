expenses = []

def submit_expense(expense_type, amount):
    if amount <= 0:
        return {
            "status": "failed",
            "message": "Invalid amount"
        }

    expense = {
        "expense_type": expense_type,
        "amount": amount,
        "status": "Pending"
    }

    expenses.append(expense)

    return {
        "status": "success",
        "expense": expense
    }