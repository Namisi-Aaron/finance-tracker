from django import forms

from .models import Transaction


class IncomeTransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ["account_recieving", "amount", "date", "description", "budget_id"]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}),
            "description": forms.Textarea(attrs={"rows": 3}),
        }


class ExpenseTransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = [
            "account_sending",
            "amount",
            "date",
            "description",
            "budget_id",
            "budget_item_id",
        ]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}),
            "description": forms.Textarea(attrs={"rows": 3}),
        }


class TransferTransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = [
            "account_sending",
            "account_recieving",
            "amount",
            "date",
            "description",
        ]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}),
            "description": forms.Textarea(attrs={"rows": 3}),
        }
