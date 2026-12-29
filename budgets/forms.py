from django import forms

from .models import Budget, BudgetItem


class BudgetForm(forms.ModelForm):
    class Meta:
        model = Budget
        fields = "__all__"


class BudgetItemForm(forms.ModelForm):
    class Meta:
        model = BudgetItem
        fields = "__all__"
