from django.conf import settings
from django.db import models


class Expense(models.Model):
    """Operating expenses not tied to a stock purchase (rent, utilities, wages, etc.)."""

    class Category(models.TextChoices):
        RENT = 'RENT', 'Rent'
        UTILITIES = 'UTILITIES', 'Utilities'
        WAGES = 'WAGES', 'Wages'
        MAINTENANCE = 'MAINTENANCE', 'Maintenance'
        OTHER = 'OTHER', 'Other'

    description = models.CharField(max_length=255)
    category = models.CharField(max_length=20, choices=Category.choices, default=Category.OTHER)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date_incurred = models.DateField()
    recorded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='expenses')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date_incurred']

    def __str__(self):
        return f'{self.description} - {self.amount}'
