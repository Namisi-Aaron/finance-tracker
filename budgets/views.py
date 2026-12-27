import calendar

from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def budgets_view(request):
    budgets = [
        {
            "id": 1,
            "month": calendar.month_name[12],
            "year": "2026",
            "planned_income": 90000,
            "status": "active",
        },
        {
            "id": 2,
            "month": calendar.month_name[1],
            "year": "2027",
            "planned_income": 100000,
            "status": "draft",
        },
        {
            "id": 3,
            "month": calendar.month_name[11],
            "year": "2026",
            "planned_income": 110000,
            "status": "closed",
        },
    ]

    context = {
        "title": "Budgets",
        "budgets": budgets,
    }

    return render(request, "budgets/budgets.html", context)


@login_required
def budget_detail_view(request, budget_id):
    # Fetch the budget details based on the budget_id
    budget = {
        "id": budget_id,
        "month": calendar.month_name[11],
        "year": "2026",
        "planned_income": 110000,
        "status": "closed",
    }

    context = {
        "title": f"Budget Details - {budget['month']} {budget['year']}",
        "budget": budget,
    }

    return render(request, "budgets/budget_detail.html", context)
