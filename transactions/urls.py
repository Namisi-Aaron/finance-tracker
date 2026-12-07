from django.urls import path

from .views import transactions_view

urlpatterns = [
    path("transactions/", transactions_view, name="transactions"),
]
