
from django.urls import path
from .views import highlights, exchange_currency , buy_currency , transaction_history

urlpatterns = [
    path('highlights/', highlights, name='highlights'),
    path('exchange_currency/', exchange_currency, name='exchange_currency'),
    path('buy/', buy_currency, name='buy_currency'),
    path('transactions/', transaction_history, name='transaction_history')

]