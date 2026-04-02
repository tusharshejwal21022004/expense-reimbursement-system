CREATE TABLE ExpenseClaims (
    id INT PRIMARY KEY,
    expense_type VARCHAR(100),
    amount DECIMAL(10,2),
    status VARCHAR(50)
);