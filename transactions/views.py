from django.shortcuts import render


def transactions_view(request):

    transactions = [
        {
            "id": 1,
            "description": "Salary for June",
            "amount": 50000.00,
            "transaction_date": "2024-06-30",
            "account_receiving": "Cash",
            "account_sending": "N/A",
        },
        {
            "id": 2,
            "description": "Grocery Shopping",
            "amount": 500.00,
            "transaction_date": "2024-06-28",
            "account_receiving": "N/A",
            "account_sending": "Mobile Money",
        },
        {
            "id": 3,
            "description": "Transfer to Savings",
            "amount": 4500.00,
            "transaction_date": "2024-06-25",
            "account_receiving": "Savings Account",
            "account_sending": "Bank",
        },
    ]

    context = {
        "title": "Transactions",
        "transactions": transactions,
    }
    return render(request, "transactions/transactions.html", context)
