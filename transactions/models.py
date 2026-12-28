from django.db import models

from budgets.models import Budget, BudgetItem
from config import settings


class TransactionCategory(models.Model):
    name = models.CharField(
        max_length=100,
        unique=True,
        choices=[
            ("income", "Income"),
            ("expense", "Expense"),
            ("transfer", "Transfer"),
        ],
    )
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


class Transaction(models.Model):
    category = models.ForeignKey(TransactionCategory, on_delete=models.CASCADE)
    budget_id = models.ForeignKey(
        Budget,
        on_delete=models.CASCADE,
        related_name="transactions",
        blank=True,
        null=True,
    )
    budget_item_id = models.ForeignKey(
        BudgetItem,
        on_delete=models.CASCADE,
        related_name="transactions",
        blank=True,
        null=True,
    )
    account_recieving = models.ForeignKey(
        "finance.FinancialAccount",
        on_delete=models.CASCADE,
        related_name="transactions_received",
    )
    account_sending = models.ForeignKey(
        "finance.FinancialAccount",
        on_delete=models.CASCADE,
        related_name="transactions_sent",
    )
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField()
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.category.name} - {self.amount} on {self.date}"
