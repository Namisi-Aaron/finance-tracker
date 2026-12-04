from django.contrib import admin

from .models import Transaction, TransactionCategory

admin.site.register(TransactionCategory)
admin.site.register(Transaction)
