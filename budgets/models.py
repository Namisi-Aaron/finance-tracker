from django.conf import settings
from django.db import models


class Budget(models.Model):

    STATUS_CHOICES = [
        ("draft", "Draft"),
        ("active", "Active"),
        ("closed", "Closed"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="budgets",
    )

    name = models.CharField(max_length=100)

    month = models.PositiveSmallIntegerField()
    year = models.PositiveSmallIntegerField()

    planned_income = models.DecimalField(
        max_digits=14,
        decimal_places=2,
        default=0,
    )

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default="draft",
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "month", "year"],
                name="unique_user_monthly_budget",
            )
        ]


class BudgetItem(models.Model):

    budget = models.ForeignKey(
        Budget,
        on_delete=models.CASCADE,
        related_name="items",
    )

    name = models.CharField(max_length=100)

    planned_amount = models.DecimalField(
        max_digits=14,
        decimal_places=2,
        default=0,
    )

    spent_amount = models.DecimalField(
        max_digits=14,
        decimal_places=2,
        default=0,
    )

    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="budget_items",
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["budget", "name"],
                name="unique_budget_item_name",
            )
        ]

    def __str__(self):
        return (
            f"{self.name} - Planned: {self.planned_amount}, Spent: {self.spent_amount}"
        )
