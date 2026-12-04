from django.db import models


class FinancialAccount(models.Model):
    name = models.CharField(
        max_length=50,
        choices=[
            ("bank", "Bank Account"),
            ("cash", "Cash"),
            ("debt", "Debt"),
            ("investment", "Investment Account"),
            ("savings", "Savings Account"),
        ],
    )

    def __str__(self):
        return self.name
