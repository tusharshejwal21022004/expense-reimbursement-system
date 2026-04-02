from models.expense_model import Expense

expenses = []


def submit_expense(expense_type, amount, expense_date, attachment):
    if amount <= 0:
        return {
            "status": "failed",
            "message": "Invalid expense amount"
        }

    expense = Expense(
        expense_id=len(expenses) + 1,
        expense_type=expense_type,
        amount=amount,
        expense_date=expense_date,
        attachment=attachment
    )

    expenses.append(expense)

    return {
        "status": "success",
        "message": "Expense submitted successfully",
        "expense": expense.to_dict()
    }