# forex_highlights/models.py

from django.db import models
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Transaction(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='forex_transactions')
    base_currency = models.CharField(max_length=3)
    target_currency = models.CharField(max_length=3)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    converted_amount = models.DecimalField(default=0,max_digits=10, decimal_places=2)
    timestamp = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default='pending')

    def __str__(self):
        return f"{self.user.username} - {self.amount} {self.base_currency} to {self.converted_amount} {self.target_currency}"


class ForexBase(models.Model):

    timestamp = models.DateTimeField(default=timezone.now)
    success = models.BooleanField(default=False)
    source = models.CharField(max_length=10, default='USD')

    class Meta:
        abstract = True

class RealTimeForex(ForexBase):
    USDAED = models.FloatField(null=True, blank=True)
    USDAFN = models.FloatField(null=True, blank=True)
    USDALL = models.FloatField(null=True, blank=True)
    usd_to_aud = models.FloatField(default=0.0)
    # Add fields for other currencies as needed

    def __str__(self):
        return f"Real-time Forex Rates - {self.timestamp}"

class HistoricalForex(ForexBase):
    USDAED = models.FloatField(null=True, blank=True)
    USDAFN = models.FloatField(null=True, blank=True)
    USDALL = models.FloatField(null=True, blank=True)
    # Add fields for other currencies as needed

    def __str__(self):
        return f"Historical Forex Rates - {self.timestamp}"

class OutputForex(ForexBase):
    USDAED = models.FloatField(null=True, blank=True)
    USDAFN = models.FloatField(null=True, blank=True)
    USDALL = models.FloatField(null=True, blank=True)
    # Add fields for other currencies as needed

    def __str__(self):
        return f"Output Forex Rates - {self.timestamp}"
