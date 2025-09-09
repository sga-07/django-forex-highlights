from django.db import models

# Create your models here.
# models.py

from django.db import models
from django.contrib.auth.models import User


class Transaction(models.Model):
    # A foreign key to the built-in User model
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    # A DecimalField representing the amount of the transaction
    amount = models.DecimalField(max_digits=10, decimal_places=2)

    # A CharField representing the currency of the transaction
    currency = models.CharField(max_length=3)

    # A DateTimeField set to auto_now_add
    timestamp = models.DateTimeField(auto_now_add=True)

    # A CharField representing the status of the transaction
    status = models.CharField(max_length=20, default='pending')

    # This method provides a human-readable representation of the model instance
    def __str__(self):
        return f"{self.user.username} - {self.amount} {self.currency}"

    # The Meta class allows you to specify additional options for the model
    class Meta:
        ordering = ['-timestamp']

