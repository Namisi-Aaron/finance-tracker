from django.urls import path

from .views import budget_detail_view, budgets_view

urlpatterns = [
    path("budgets/", budgets_view, name="budgets"),
    path("budgets/<int:budget_id>/", budget_detail_view, name="budget_detail"),
]
