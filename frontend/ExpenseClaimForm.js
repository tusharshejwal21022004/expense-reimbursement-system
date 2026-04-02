import React from 'react';

function ExpenseClaimForm() {
  return (
    <form>
      <input type="text" placeholder="Expense Type" />
      <input type="number" placeholder="Amount" />
      <button type="submit">Submit Expense</button>
    </form>
  );
}

export default ExpenseClaimForm;