from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .forms import (
    ExpenseTransactionForm,
    IncomeTransactionForm,
    TransferTransactionForm,
)


@login_required
def transactions_view(request):

    transactions = [
        {
            "id": 1,
            "description": "Salary for June",
            "amount": 50000.00,
            "transaction_date": "2024-06-30",
            "account_receiving": "Cash",
            "account_sending": "N/A",
            "category": "Income",
        },
        {
            "id": 2,
            "description": "Grocery Shopping",
            "amount": 500.00,
            "transaction_date": "2024-06-28",
            "account_receiving": "N/A",
            "account_sending": "Mobile Money",
            "category": "Expense",
        },
        {
            "id": 3,
            "description": "Transfer to Savings",
            "amount": 4500.00,
            "transaction_date": "2024-06-25",
            "account_receiving": "Savings Account",
            "account_sending": "Bank",
            "category": "Transfer",
        },
    ]

    if request.method == "POST":
        if "income_submit" in request.POST:
            income_form = IncomeTransactionForm(request.POST)
            if income_form.is_valid():
                income_form.save()
        elif "expense_submit" in request.POST:
            expense_form = ExpenseTransactionForm(request.POST)
            if expense_form.is_valid():
                expense_form.save()
        elif "transfer_submit" in request.POST:
            transfer_form = TransferTransactionForm(request.POST)
            if transfer_form.is_valid():
                transfer_form.save()

    context = {
        "title": "Transactions",
        "transactions": transactions,
        "income_form": IncomeTransactionForm(),
        "expense_form": ExpenseTransactionForm(),
        "transfer_form": TransferTransactionForm(),
    }

    return render(request, "transactions/transactions.html", context)
