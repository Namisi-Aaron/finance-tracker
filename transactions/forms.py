from django import forms

from .models import Transaction


class IncomeTransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ["account_recieving", "amount", "date", "description"]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}),
        }


class ExpenseTransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ["account_sending", "amount", "date", "description"]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}),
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
        }
