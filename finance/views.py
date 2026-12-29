from django.shortcuts import render


# Create your views here.
def dashboard(request):

    transactions = [
        {
            "id": 1,
            "budget_item_id": 1,
            "category": "expense",
            "description": "Office Chair Purchase",
            "amount": 7000,
            "date": "Nov 14, 2026",
            "time": "10:30 AM",
        },
        {
            "id": 3,
            "budget_item_id": 3,
            "category": "expense",
            "description": "Concert Tickets Purchase",
            "amount": 4000,
            "date": "Nov 15, 2026",
            "time": "6:00 PM",
        },
        {
            "id": 4,
            "budget_item_id": 3,
            "category": "income",
            "description": "Salary Payment",
            "amount": 43000,
            "date": "Nov 3, 2026",
            "time": "3:00 PM",
        },
        {
            "id": 5,
            "budget_item_id": 3,
            "category": "transfer",
            "description": "Bank to Cash Transfer",
            "amount": 43000,
            "date": "Nov 5, 2026",
            "time": "4:00 PM",
        },
    ]

    budget_items = [
        {
            "id": 5,
            "name": "House Shopping",
            "planned_amount": 2600,
            "spent_amount": 3000,
            "amount_saved": -400,
            "display_amount": abs(-400),
            "progress": min((3000 / 2600) * 100, 100) if 2600 > 0 else 100,
        },
        {
            "id": 1,
            "name": "Office Chair",
            "planned_amount": 7500,
            "spent_amount": 7000,
            "amount_saved": 500,
            "display_amount": abs(500),
            "progress": min((7000 / 7500) * 100, 100),
        },
        {
            "id": 2,
            "name": "Food",
            "planned_amount": 15000,
            "spent_amount": 15000,
            "amount_saved": 0,
            "display_amount": abs(0),
            "progress": min((15000 / 15000) * 100, 100) if 15000 > 0 else 100,
        },
        {
            "id": 3,
            "name": "Concert Tickets (B&W)",
            "planned_amount": 3000,
            "spent_amount": 4000,
            "amount_saved": -1000,
            "display_amount": abs(-1000),
            "progress": min((4000 / 3000) * 100, 100) if 3000 > 0 else 100,
        },
        {
            "id": 4,
            "name": "Concert Tickets (SolFest)",
            "planned_amount": 0,
            "spent_amount": 5000,
            "amount_saved": -5000,
            "display_amount": abs(-5000),
            "progress": min((5000 / 0) * 100, 100) if 0 > 0 else 100,
        },
    ]

    context = {
        "title": "Dashboard",
        "transactions": transactions,
        "budget_items": budget_items,
    }

    return render(request, "finance/dashboard.html", context)
