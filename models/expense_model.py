class Expense:
    def __init__(self, expense_id, expense_type, amount, expense_date, attachment, status="Pending"):
        self.expense_id = expense_id
        self.expense_type = expense_type
        self.amount = amount
        self.expense_date = expense_date
        self.attachment = attachment
        self.status = status

    def to_dict(self):
        return {
            "expense_id": self.expense_id,
            "expense_type": self.expense_type,
            "amount": self.amount,
            "expense_date": self.expense_date,
            "attachment": self.attachment,
            "status": self.status
        }